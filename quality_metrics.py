# -*- coding: utf-8 -*-
"""
quality_metrics.py

A small tool for measuring code quality of Python solutions using
established software engineering metrics, in order to compare candidate
implementations (for example, different AI-generated solutions to the
same problem) on more than just "does it work?".

Metrics used:
- Cyclomatic Complexity (via radon)   -> how many independent paths through the code
- Maintainability Index (via radon)  -> a 0-100 composite score (higher = easier to maintain)
- Lines of Code (LOC)                -> raw and logical line counts
- A simple readability heuristic     -> average identifier length + comment ratio

Author: Sahrish Anfal
"""

from radon.complexity import cc_visit
from radon.metrics import mi_visit
from radon.raw import analyze as raw_analyze

import re


class CodeQualityAnalyzer:
    """Computes a set of software engineering quality metrics for a Python code snippet."""

    def __init__(self, source_code, label="Unnamed Solution"):
        self.source_code = source_code
        self.label = label

    def cyclomatic_complexity(self):
        """
        Returns the average cyclomatic complexity across all functions/methods
        found in the snippet. Lower is generally better (simpler control flow).
        """
        complexity_blocks = cc_visit(self.source_code)
        if not complexity_blocks:
            return 0.0
        total_complexity = sum(block.complexity for block in complexity_blocks)
        return total_complexity / len(complexity_blocks)

    def maintainability_index(self):
        """
        Returns the Maintainability Index (0-100 scale).
        Above 20 is generally considered maintainable; below that is a warning sign.
        """
        return mi_visit(self.source_code, multi=True)

    def lines_of_code(self):
        """Returns raw metrics: total lines, logical lines, blank lines, comment lines."""
        raw_metrics = raw_analyze(self.source_code)
        return {
            "loc": raw_metrics.loc,
            "lloc": raw_metrics.lloc,
            "blank_lines": raw_metrics.blank,
            "comment_lines": raw_metrics.comments,
        }

    def readability_score(self):
        """
        A simple, transparent readability heuristic (not a standardized metric):
        combines average identifier length and comment density into a single
        0-100 style score, purely for illustrative comparison purposes.
        """
        identifiers = re.findall(r"\b[a-zA-Z_][a-zA-Z0-9_]*\b", self.source_code)
        meaningful_identifiers = [i for i in identifiers if len(i) > 1]

        if not meaningful_identifiers:
            avg_identifier_length = 0
        else:
            avg_identifier_length = sum(len(i) for i in meaningful_identifiers) / len(meaningful_identifiers)

        raw_metrics = raw_analyze(self.source_code)
        total_lines = max(raw_metrics.loc, 1)
        comment_ratio = raw_metrics.comments / total_lines

        # Simple weighted combination, capped at 100, just for relative comparison
        score = min(100, (avg_identifier_length * 6) + (comment_ratio * 100))
        return round(score, 1)

    def full_report(self):
        loc_data = self.lines_of_code()
        return {
            "label": self.label,
            "cyclomatic_complexity": round(self.cyclomatic_complexity(), 2),
            "maintainability_index": round(self.maintainability_index(), 2),
            "lines_of_code": loc_data["loc"],
            "logical_lines_of_code": loc_data["lloc"],
            "comment_lines": loc_data["comment_lines"],
            "readability_score": self.readability_score(),
        }

    def print_report(self):
        report = self.full_report()
        print(f"\n--- {report['label']} ---")
        print(f"Cyclomatic Complexity : {report['cyclomatic_complexity']}")
        print(f"Maintainability Index : {report['maintainability_index']} / 100")
        print(f"Lines of Code (LOC)   : {report['lines_of_code']}")
        print(f"Logical Lines of Code : {report['logical_lines_of_code']}")
        print(f"Comment Lines         : {report['comment_lines']}")
        print(f"Readability Score     : {report['readability_score']} / 100")
        return report
