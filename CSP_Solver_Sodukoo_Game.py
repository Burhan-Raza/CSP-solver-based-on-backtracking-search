import copy
from collections import deque


def display(board):
    for r in range(9):
        if r != 0 and r % 3 == 0:
            print("------+-------+------")
        row_line = ""
        for c in range(9):
            if c != 0 and c % 3 == 0:
                row_line += "| "
            row_line += (str(board[r][c]) if board[r][c] != 0 else ".") + " "
        print(row_line)
    print()


def read_board_from_file(filename):
    board = []
    with open(filename, "r") as f:
        for line in f:
            board.append([int(ch) for ch in line.strip()])
    return board


def neighbors(r, c):
    adj = set()
    adj.update((r, j) for j in range(9) if j != c)
    adj.update((i, c) for i in range(9) if i != r)
    br, bc = 3 * (r // 3), 3 * (c // 3)
    for i in range(br, br + 3):
        for j in range(bc, bc + 3):
            if (i, j) != (r, c):
                adj.add((i, j))
    return adj


NEIGHBORS = {(i, j): neighbors(i, j) for i in range(9) for j in range(9)}


def init_domains(board):
    dom = {}
    for i in range(9):
        for j in range(9):
            if board[i][j] != 0:
                dom[(i, j)] = {board[i][j]}
            else:
                dom[(i, j)] = set(range(1, 10))
    return dom


def enforce_ac3(domains):
    queue = deque((xi, xj) for xi in domains for xj in NEIGHBORS[xi])
    while queue:
        xi, xj = queue.popleft()
        if reduce_domain(domains, xi, xj):
            if not domains[xi]:
                return False
            for xk in NEIGHBORS[xi]:
                if xk != xj:
                    queue.append((xk, xi))
    return True


def reduce_domain(domains, xi, xj):
    changed = False
    for val in set(domains[xi]):
        if domains[xj] == {val}:
            domains[xi].remove(val)
            changed = True
    return changed


calls = 0
fails = 0


def choose_var(assign, domains):
    unassigned = [v for v in domains if v not in assign]
    return min(unassigned, key=lambda x: len(domains[x]))


def domain_order(var, domains):
    return sorted(domains[var])


def propagate(assign, domains, var, val):
    new_dom = copy.deepcopy(domains)
    new_dom[var] = {val}
    for nb in NEIGHBORS[var]:
        if nb not in assign:
            new_dom[nb].discard(val)
            if not new_dom[nb]:
                return False, None
    return True, new_dom


def dfs(assign, domains):
    global calls, fails
    calls += 1

    if len(assign) == 81:
        return assign

    var = choose_var(assign, domains)

    for val in domain_order(var, domains):
        if all(assign.get(nb) != val for nb in NEIGHBORS[var]):
            assign[var] = val

            ok, new_dom = propagate(assign, domains, var, val)
            if ok:
                dom_copy = copy.deepcopy(new_dom)
                if enforce_ac3(dom_copy):
                    result = dfs(assign, dom_copy)
                    if result:
                        return result

            del assign[var]

    fails += 1
    return None


def solve_sudoku(board):
    global calls, fails
    calls, fails = 0, 0

    domains = init_domains(board)

    assignment = {
        (i, j): board[i][j]
        for i in range(9)
        for j in range(9)
        if board[i][j] != 0
    }

    if not enforce_ac3(domains):
        return None

    result = dfs(assignment, domains)

    if not result:
        return None

    solved = [[0] * 9 for _ in range(9)]
    for (i, j), v in result.items():
        solved[i][j] = v

    return solved


def execute(filename):
    global calls, fails

    print("=" * 50)
    print(f" FILE: {filename}")
    print("=" * 50)

    try:
        board = read_board_from_file(filename)
    except:
        print("File not found.\n")
        return

    print("Input:")
    display(board)

    solution = solve_sudoku(board)

    if solution:
        print("Output:")
        display(solution)
    else:
        print("No solution found.")

    print(f"Calls   : {calls}")
    print(f"Failures: {fails}")
    print()


def menu():
    while True:
        print("Sudoku CSP Solver")
        print("1. Solve EASY board")
        print("2. Solve MEDIUM board")
        print("3. Solve HARD board")
        print("4. Solve VERY HARD board")
        print("5. Solve ALL boards")
        print("0. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            execute("easy.txt")
        elif choice == "2":
            execute("medium.txt")
        elif choice == "3":
            execute("hard.txt")
        elif choice == "4":
            execute("very_hard.txt")
        elif choice == "5":
            for f in ["easy.txt", "medium.txt", "hard.txt", "very_hard.txt"]:
                execute(f)
        elif choice == "0":
            print("Exiting...")
            break
        else:
            print("Invalid choice.\n")


if __name__ == "__main__":
    menu()