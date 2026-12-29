package com.github.javaparser;

import static org.junit.jupiter.api.Assertions.*;

import java.util.List;

import com.github.javaparser.ast.CompilationUnit;
import com.github.javaparser.ast.Node;
import com.github.javaparser.ast.TreeTraversal;
import org.junit.jupiter.api.Test;

/**
 * Reproduces the bug where {@link Node.PostOrderIterator} throws
 * {@link java.util.EmptyStackException} when the root node has no children.
 *
 * The expected behavior is that a post‑order traversal of a solitary root
 * returns a list containing only that root node.
 */
public class TestSelfRepro_4538 {

    @Test
    public void postOrderTraversalOfRootWithoutChildrenShouldReturnRootOnly() {
        // Create a CompilationUnit with no child nodes.
        CompilationUnit root = new CompilationUnit();

        // Perform a post‑order traversal.
        List<Node> nodes = root.findAll(Node.class, TreeTraversal.POSTORDER);

        // Verify that traversal succeeded and returned exactly the root.
        assertNotNull(nodes, "Resulting node list should not be null");
        assertEquals(1, nodes.size(), "Post‑order traversal of a solitary root should contain exactly one node");
        assertSame(root, nodes.get(0), "The node returned should be the original root instance");
    }
}
