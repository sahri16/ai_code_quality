# -*- coding: utf-8 -*-
"""
compare_solutions.py

Compares "verbose" vs "optimized" candidate solutions to the same problem
using the CodeQualityAnalyzer, to illustrate how measurable software
engineering metrics can be used to evaluate and rank functionally
equivalent code -- for example, different candidate outputs from an
AI code-generation tool.

Author: Sahrish Anfal
"""

import os
from quality_metrics import CodeQualityAnalyzer

SAMPLES_FOLDER = os.path.join(os.path.dirname(__file__), "sample_solutions")

# Each tuple is (problem_name, verbose_filename, optimized_filename)
PROBLEM_PAIRS = [
    ("Sum of List", "sum_list_verbose.py", "sum_list_optimized.py"),
    ("Prime Number Check", "is_prime_verbose.py", "is_prime_optimized.py"),
    ("Remove Duplicates", "remove_duplicates_verbose.py", "remove_duplicates_optimized.py"),
]


def load_code(filename):
    filepath = os.path.join(SAMPLES_FOLDER, filename)
    with open(filepath, "r") as f:
        return f.read()


def compare_pair(problem_name, verbose_filename, optimized_filename):
    print(f"\n{'=' * 60}")
    print(f"Problem: {problem_name}")
    print(f"{'=' * 60}")

    verbose_code = load_code(verbose_filename)
    optimized_code = load_code(optimized_filename)

    verbose_report = CodeQualityAnalyzer(verbose_code, label="Verbose Version").print_report()
    optimized_report = CodeQualityAnalyzer(optimized_code, label="Optimized Version").print_report()

    print("\nComparison Summary:")
    print(f"  LOC reduced from {verbose_report['lines_of_code']} to {optimized_report['lines_of_code']} "
          f"({verbose_report['lines_of_code'] - optimized_report['lines_of_code']} fewer lines)")

    mi_change = optimized_report['maintainability_index'] - verbose_report['maintainability_index']
    print(f"  Maintainability Index changed by {mi_change:+.2f} points")

    cc_change = optimized_report['cyclomatic_complexity'] - verbose_report['cyclomatic_complexity']
    print(f"  Cyclomatic Complexity changed by {cc_change:+.2f}")

    return verbose_report, optimized_report


def main():
    all_results = []
    for problem_name, verbose_file, optimized_file in PROBLEM_PAIRS:
        result = compare_pair(problem_name, verbose_file, optimized_file)
        all_results.append((problem_name, result))

    print(f"\n{'=' * 60}")
    print("Overall Summary Table")
    print(f"{'=' * 60}")
    print(f"{'Problem':<22}{'Version':<20}{'CC':<8}{'MI':<8}{'LOC':<6}{'Readability':<12}")
    for problem_name, (verbose_report, optimized_report) in all_results:
        for report in (verbose_report, optimized_report):
            print(f"{problem_name:<22}{report['label']:<20}"
                  f"{report['cyclomatic_complexity']:<8}"
                  f"{report['maintainability_index']:<8}"
                  f"{report['lines_of_code']:<6}"
                  f"{report['readability_score']:<12}")


if __name__ == "__main__":
    main()
