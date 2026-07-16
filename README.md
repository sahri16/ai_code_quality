# AI-Generated Code Quality Comparison — Mini Study

A small tool that measures software engineering quality metrics
(Cyclomatic Complexity, Maintainability Index, Lines of Code, and a simple
readability heuristic) to compare candidate code solutions to the same
problem — for example, different outputs an AI coding assistant might
produce for the same task.

## Why This Project

Generative AI tools can produce multiple valid solutions to the same coding
problem, often varying widely in verbosity and style. Rather than judging
"which version is better" subjectively, this project uses established,
measurable software engineering metrics to evaluate candidate solutions —
in the same empirical spirit as software quality research that measures
outcomes rather than assuming them.

## What This Project Does

For each problem, two versions are compared:
- A **verbose** version, written in a style similar to unrefined AI output
  (defensive checks, explicit loops, minimal reuse of built-in functions).
- An **optimized** version, using more idiomatic, concise code.

Each version is scored on:
- **Cyclomatic Complexity** — number of independent paths through the code
- **Maintainability Index** — a 0–100 composite score (higher = easier to maintain)
- **Lines of Code (LOC)** — raw and logical line counts
- **Readability Score** — a simple illustrative heuristic combining average
  identifier length and comment density (not a standardized metric)

## Sample Problems Included

1. Sum of a list of numbers
2. Prime number check
3. Remove duplicates from a list

Each has a `_verbose.py` and `_optimized.py` version in `sample_solutions/`.

## Setup and Running

```bash
pip install radon
python compare_solutions.py
```

## An Unexpected Finding

Across all three problems, the **verbose version scored a higher
Maintainability Index** than the optimized version, even though it had far
more lines of code. This was not what I initially expected.

Looking into why: radon's Maintainability Index formula is based on
Halstead Volume, Cyclomatic Complexity, and Lines of Code together, and it
does not simply reward shorter code — very short functions can actually
score lower if they pack more logic into fewer lines (higher Halstead
volume per line), and the formula does not account for real-world
readability factors like meaningful naming or PEP 8 style.

This is a useful, honest result: it shows that a single metric like
Maintainability Index should not be used in isolation to judge code
quality, and that combining multiple metrics (as this tool does) gives a
more complete picture than relying on any one number.

## Extending This Project

The tool is designed so that real AI-generated code can be dropped in
directly:

1. Generate multiple solutions to the same problem using an AI coding
   assistant (e.g., ChatGPT, Copilot).
2. Save each as a `.py` file in `sample_solutions/`.
3. Add the filenames to `PROBLEM_PAIRS` in `compare_solutions.py`.
4. Run the script to get a quality comparison.

## Author

Sahrish Anfal
