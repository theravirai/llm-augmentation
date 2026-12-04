import json
import subprocess
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional

from .sootup_runner import SootUpContainerRunner


class McpClient:
    """
    Subprocess client for SootUpMcpServer implementing JSON-RPC 2.0 over standard I/O
    inside a Java 17 Docker container.
    """

    def __init__(
        self,
        sootup_engine_dir: str | Path,
        default_target_dir: str | Path | Iterable[str | Path] | None = None,
        library_paths: str | Path | Iterable[str | Path] | None = None,
        runtime_paths: str | Path | Iterable[str | Path] | None = None,
        cache_dir: Optional[Path] = None,
        runtime_dir: Optional[Path] = None,
        repo_context: Optional[Any] = None,
    ):
        self.engine_dir = Path(sootup_engine_dir).resolve()
        if repo_context is not None:
            default_target_dir = default_target_dir or repo_context.target_classes_dirs
            library_paths = library_paths or repo_context.dependency_jars
            runtime_paths = runtime_paths or repo_context.runtime_artifacts
            cache_dir = cache_dir or repo_context.cache_dir
            runtime_dir = runtime_dir or repo_context.runtime_dir

        self.runner = SootUpContainerRunner(self.engine_dir)
        (
            self._mounts,
            self.mapped_target_dir,
            self.mapped_library_paths,
            self.mapped_runtime_paths,
        ) = self.runner.prepare_mounts_and_paths(
            target_dirs=default_target_dir,
            library_paths=library_paths,
            runtime_paths=runtime_paths,
            cache_dir=cache_dir,
            runtime_dir=runtime_dir,
        )
        self.default_target_dir = self.mapped_target_dir
        self.process: Optional[subprocess.Popen] = None
        self._request_id = 0
        self._start_server()

    def _start_server(self):
        self.runner.ensure_ready()
        cmd = self.runner.build_stdio_mcp_command(
            mounts=self._mounts,
            mapped_target_dir=self.mapped_target_dir,
            mapped_library_paths=self.mapped_library_paths,
            mapped_runtime_paths=self.mapped_runtime_paths,
        )

        self.process = subprocess.Popen(
            cmd,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            bufsize=1,
            cwd=self.engine_dir,
        )

        self._initialize()

    def _next_id(self) -> int:
        self._request_id += 1
        return self._request_id

    def _send_request(self, method: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        if not self.process or self.process.poll() is not None:
            raise RuntimeError("SootUp MCP Server process is not running.")

        req_id = self._next_id()
        payload: Dict[str, Any] = {
            "jsonrpc": "2.0",
            "id": req_id,
            "method": method,
        }
        if params is not None:
            payload["params"] = params

        line = json.dumps(payload) + "\n"
        self.process.stdin.write(line)
        self.process.stdin.flush()

        resp_line = self.process.stdout.readline()
        if not resp_line:
            stderr_out = self.process.stderr.read()
            raise RuntimeError(f"SootUp MCP Server closed stream unexpectedly. Stderr: {stderr_out}")

        resp = json.loads(resp_line.strip())
        if "error" in resp:
            raise RuntimeError(f"MCP RPC Error ({resp['error'].get('code')}): {resp['error'].get('message')}")

        return resp.get("result", {})

    def _initialize(self):
        init_options: Dict[str, str] = {}
        if self.mapped_target_dir:
            init_options["target_dir"] = self.mapped_target_dir
        if self.mapped_library_paths:
            init_options["library_paths"] = self.mapped_library_paths
        if self.mapped_runtime_paths:
            init_options["runtime_paths"] = self.mapped_runtime_paths

        init_params: Dict[str, Any] = {
            "protocolVersion": "2024-11-05",
            "clientInfo": {
                "name": "llm-augmentation-client",
                "version": "1.0.0",
            },
        }
        if init_options:
            init_params["initializationOptions"] = init_options

        self._send_request("initialize", init_params)

        notif = {
            "jsonrpc": "2.0",
            "method": "notifications/initialized",
        }
        self.process.stdin.write(json.dumps(notif) + "\n")
        self.process.stdin.flush()

    def list_tools(self) -> List[Dict[str, Any]]:
        res = self._send_request("tools/list")
        return res.get("tools", [])

    def call_tool(self, tool_name: str, arguments: Dict[str, Any]) -> str:
        """
        Calls a SootUp static analysis tool inside the Java 17 container.
        Returns the formatted string response from the static analyzer.
        """
        params = {
            "name": tool_name,
            "arguments": arguments,
        }
        res = self._send_request("tools/call", params)
        content = res.get("content", [])
        if content and isinstance(content, list):
            text_items = [item.get("text", "") for item in content if item.get("type") == "text"]
            return "\n".join(text_items)
        return str(res)

    def close(self):
        if self.process:
            try:
                if self.process.stdin and not self.process.stdin.closed:
                    self.process.stdin.close()
                self.process.wait(timeout=2)
            except Exception:
                try:
                    self.process.terminate()
                    self.process.wait(timeout=3)
                except Exception:
                    self.process.kill()
            finally:
                self.process = None

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()
