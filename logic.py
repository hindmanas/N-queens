# logic.py

def is_attacked(r, c, queens):
    for qr, qc in queens:
        if r == qr or c == qc or abs(r - qr) == abs(c - qc):
            return True
    return False


def solve_n_queens(n):
    solutions = []

    def backtrack(row, queens):
        if row == n:
            solutions.append(queens[:])
            return

        for col in range(n):
            if not is_attacked(row, col, queens):
                queens.append((row, col))
                backtrack(row + 1, queens)
                queens.pop()

    backtrack(0, [])
    return solutions