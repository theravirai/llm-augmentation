package com.github.javaparser.symbolsolver.javaparsermodel;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

import com.github.javaparser.JavaParser;
import com.github.javaparser.ast.CompilationUnit;
import com.github.javaparser.ast.expr.MethodCallExpr;
import com.github.javaparser.ast.expr.TextBlockLiteralExpr;
import com.github.javaparser.resolution.declarations.ResolvedMethodDeclaration;
import com.github.javaparser.resolution.model.SymbolReference;
import com.github.javaparser.symbolsolver.javaparsermodel.JavaParserFacade;
import com.github.javaparser.symbolsolver.resolution.typesolvers.ReflectionTypeSolver;
import org.junit.jupiter.api.Test;

class TestSelfRepro_4561 {

    @Test
    void resolvesFormattedOnTextBlock() {
        String code = ""
                + "class Test {\n"
                + "    void m() {\n"
                + "        \"Hello single %s!\".formatted(\"world\");\n"
                + "        \"\"\"\n"
                + "            Hello multiple %s!\n"
                + "        \"\"\".formatted(\"world\");\n"
                + "    }\n"
                + "}\n";

        CompilationUnit cu = new JavaParser().parse(code).getResult()
                .orElseThrow(() -> new AssertionError("Failed to parse code"));

        // Find the MethodCallExpr whose scope is a TextBlockLiteralExpr
        MethodCallExpr textBlockCall = cu.findAll(MethodCallExpr.class).stream()
                .filter(mce -> mce.getScope().isPresent()
                        && mce.getScope().get() instanceof TextBlockLiteralExpr)
                .findFirst()
                .orElseThrow(() -> new AssertionError("Could not find formatted call on text block"));

        ReflectionTypeSolver typeSolver = new ReflectionTypeSolver();
        SymbolReference<ResolvedMethodDeclaration> solved = JavaParserFacade.get(typeSolver).solve(textBlockCall);

        assertTrue(solved.isSolved(), "The formatted method on a text block should be resolved");
        assertEquals(
                "java.lang.String.formatted(java.lang.Object...)",
                solved.getCorrespondingDeclaration().getQualifiedSignature(),
                "Resolved signature should match String.formatted"
        );
    }
}
