# Python Interview Practice

For beginner concept notes and runnable examples, see [Python Basics](docs/README.md).

This collection contains prompts only: no hints, walkthroughs, or solutions. Problems are
paraphrased from classic interview patterns and grouped by typical difficulty.

Your reusable implementation workspace is under
[`algo-dsa/`](algo-dsa/README.md), organized separately from these practice prompts.

## How to use the collection

1. Open one problem module and implement the named target function or class.
2. Turn the documented cases into tests with `pytest` or `unittest`.
3. State a brute-force approach, then improve its time and space complexity.
4. Revisit missed problems using spaced repetition.

For linked-list and tree problems, examples use array notation:

- A linked list such as `[1, 2, 3]` means `1 -> 2 -> 3`.
- A tree uses level-order values with `None` for missing children.
- Graph adjacency lists use zero-based node labels unless stated otherwise.

## Curated path

- [Easy](Easy/README.md): 12 foundation problems
- [Medium](Medium/README.md): 21 core interview problems
- [Hard](Hard/README.md): 7 advanced synthesis problems
- [Algorithms and data structures](algo-dsa/README.md): implementation workspace

The distribution is deliberately medium-heavy because most interview coding rounds focus on
medium-difficulty questions. Start with Easy, but rotate topics rather than finishing one topic
at a time.

## Curation basis

The selection cross-references LeetCode's
[Top Interview 150](https://leetcode.com/studyplan/top-interview-150/) and the
[Grind 75 methodology](https://www.techinterviewhandbook.org/grind75/faq). Statements and test
cases in this repository are independently paraphrased for offline practice.
