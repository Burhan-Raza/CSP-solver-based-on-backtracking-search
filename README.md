# 🧩 Sudoku CSP Solver (Backtracking + AC-3)

## 📌 Overview

This project is a **Constraint Satisfaction Problem (CSP) based Sudoku Solver** implemented in Python. It efficiently solves Sudoku puzzles using:

* ✅ **Backtracking Search**
* ✅ **AC-3 (Arc Consistency Algorithm)**
* ✅ **Forward Checking**
* ✅ **MRV Heuristic (Minimum Remaining Values)**

The solver can handle puzzles of varying difficulty levels, from easy to very hard.

---

## ⚙️ Features

* Solves 9×9 Sudoku puzzles
* Uses CSP techniques for efficient solving
* Supports multiple difficulty levels:

  * Easy
  * Medium
  * Hard
  * Very Hard
* Displays:

  * Input board
  * Solved output
  * Number of recursive calls
  * Number of failures (backtracks)

---

## 🧠 Algorithms Used

### 1. Backtracking Search

Recursively assigns values to variables while respecting constraints.

### 2. AC-3 (Arc Consistency)

Ensures domains remain consistent by removing invalid values.

### 3. Forward Checking

Reduces domains of neighboring variables after assignment.

### 4. MRV Heuristic

Selects the variable with the smallest domain to improve efficiency.

---

## 📂 Project Structure

```
📁 Sudoku-CSP-Solver
│── main.py
│── easy.txt
│── medium.txt
│── hard.txt
│── very_hard.txt
│── README.md
```

---

## 📝 Input Format

Each Sudoku board is stored in a `.txt` file:

* 9 lines
* Each line contains 9 digits (0 represents empty cell)

### Example:

```
530070000
600195000
098000060
800060003
400803001
700020006
060000280
000419005
000080079
```

---

## ▶️ How to Run

1. Clone the repository:

```bash
git clone https://github.com/your-username/sudoku-csp-solver.git
cd sudoku-csp-solver
```

2. Run the program:

```bash
python main.py
```

3. Choose an option from the menu:

```
1. Solve EASY board
2. Solve MEDIUM board
3. Solve HARD board
4. Solve VERY HARD board
5. Solve ALL boards
0. Exit
```

---

## 🖥️ Sample Output

```
==================================================
 FILE: easy.txt
==================================================

Input:
5 3 . | . 7 . | . . .
...

Output:
5 3 4 | 6 7 8 | 9 1 2
...

Calls   : 123
Failures: 10
```

---

## 📊 Performance Metrics

* **Calls** → Number of recursive DFS calls
* **Failures** → Number of backtracking steps

---

## 🚀 Future Improvements

* GUI-based Sudoku solver
* Support for different grid sizes
* Performance optimization with advanced heuristics
* Visualization of solving steps

---

## 👨‍💻 Author

**Burhan Raza**

---

## 📜 License

This project is open-source and available under the MIT License.

---

⭐ *If you like this project, don't forget to star the repository!*
