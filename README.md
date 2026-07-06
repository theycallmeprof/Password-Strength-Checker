# Password Strength Checker 🛡️

## Overview
A robust, Python-based Password Strength Checker developed as **Project 1** for the **Decode Labs Industrial Training Kit (Batch 2026)**. This tool analyzes password security through strict rule-based validation, focusing on string-handling, conditional logic, and computational efficiency. 

Unlike basic checkers, this project emphasizes **Defensive Logic** by implementing Pythonic optimization (O(n) linear scanning) to evaluate exponential brute-force risks.

## Key Features 🔑
* **Entropy Analysis:** Evaluates password strength based on length, uppercase/lowercase letters, numerical digits, and special symbols.
* **Algorithmic Efficiency:** Uses Python's C-optimized `any()` built-in function with short-circuit execution for faster, linear-time validation (avoiding slow, verbose manual loops).
* **Actionable Recommendations:** Provides immediate, specific feedback on how to improve weak passwords.
* **Security Focused:** Designed with an understanding of core security concepts, including Unicode entropy spaces (143,000+ possibilities vs 256 ASCII) and data volatility considerations (RAM scraping risks).

## Installation & Usage 🚀
1. Clone the repository:
   ```bash
   git clone [https://github.com/theycallmeprof/Password-Strength-Checker.git](https://github.com/theycallmeprof/Password-Strength-Checker.git)