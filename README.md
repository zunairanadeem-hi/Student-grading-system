# Student Grading & Palindrome Checker

## BLUF (Bottom Line Up Front)

**What it does:** A lightweight, zero-dependency Python CLI script that calculates total and average marks across three subjects to assign a letter grade (`A`, `B`, or `F`), followed by a string-slicing check to determine if an entered word is a palindrome.

- **Tech Stack:** Python 3.x (Standard Library only)
- **Key Concepts Used:** Dictionaries, conditional branching (`if/elif/else`), arithmetic operations, and string slicing (`[::-1]`)
- **Quick Run:** `python main.py`

---

## Features

- **Subject Marks Input:** Collects integer marks for Math, Science, and English.
- **Dictionary Storage:** Stores subject scores inside `student_dict` for structured lookup.
- **Total & Average Calculation:** Computes the sum and mean across all three subjects.
- **Grade Assignment:** Evaluates the average score and outputs a corresponding grade.
- **Palindrome Verification:** Reverses an input string via `[::-1]` and checks for an exact match.

## Prerequisites

- **Python 3.x** installed on your system.

## How to Run

1. Clone the repository:
   ```bash
   git clone [https://github.com/zunairanadeemhi/Student-grading-system.git](https://github.com/zunairanadeemhi/Student-grading-system.git)
