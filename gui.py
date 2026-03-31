# gui.py

import tkinter as tk
from tkinter import messagebox
from logic import is_attacked, solve_n_queens

N = 4
CELL_SIZE = 90

class NQueenGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("N-Queen Visualizer")

        self.canvas = tk.Canvas(root, width=N * CELL_SIZE, height=N * CELL_SIZE)
        self.canvas.pack()

        self.queens = []

        self.queen_img = tk.PhotoImage(file="assets/queen.png").subsample(10, 10)
        self.image_ref = self.queen_img

        self.all_solutions = solve_n_queens(N)

        self.valid_solutions = []
        self.solution_index = 0

        self.canvas.bind("<Button-1>", self.place_queen)

        # Buttons
        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=5)

        tk.Button(btn_frame, text="Reset", command=self.reset).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="Next Move", command=self.next_move).grid(row=0, column=1, padx=5)

        self.status = tk.Label(root, text="Place queens manually")
        self.status.pack()

        self.inventory_canvas = tk.Canvas(root, width=N * CELL_SIZE, height=80)
        self.inventory_canvas.pack()

        self.draw_board()
        self.draw_inventory()

    def draw_board(self):
        self.canvas.delete("all")

        for r in range(N):
            for c in range(N):
                x1 = c * CELL_SIZE
                y1 = r * CELL_SIZE
                x2 = x1 + CELL_SIZE
                y2 = y1 + CELL_SIZE

                if len(self.queens) == 0:
                    color = "white" if (r + c) % 2 == 0 else "gray"
                else:
                    if is_attacked(r, c, self.queens):
                        color = "#ff9999"
                    else:
                        color = "#99ff99"

                self.canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="black")

        for (r, c) in self.queens:
            x = c * CELL_SIZE + CELL_SIZE // 2
            y = r * CELL_SIZE + CELL_SIZE // 2
            self.canvas.create_image(x, y, image=self.queen_img)

    def draw_inventory(self):
        self.inventory_canvas.delete("all")

        remaining = N - len(self.queens)

        for i in range(remaining):
            x = 50 + i * 80
            y = 40
            self.inventory_canvas.create_image(x, y, image=self.queen_img)

    def place_queen(self, event):
        r = event.y // CELL_SIZE
        c = event.x // CELL_SIZE

        if (r, c) in self.queens:
            self.queens.remove((r, c))
        else:
            if len(self.queens) < N:
                if len(self.queens) > 0 and is_attacked(r, c, self.queens):
                    messagebox.showwarning("Restricted Area", "❌ Invalid position!")
                    return
                self.queens.append((r, c))

        self.valid_solutions = []
        self.solution_index = 0

        self.draw_board()
        self.draw_inventory()
        self.check_status()

    def prepare_solutions(self):
        self.valid_solutions = []

        for sol in self.all_solutions:
            if all(q in sol for q in self.queens):
                self.valid_solutions.append(sol)

    def next_move(self):
        self.prepare_solutions()

        if not self.valid_solutions:
            messagebox.showinfo("No Solution", "❌ No solution exists for this placement.")
            return

        current_sol = self.valid_solutions[self.solution_index]

        for pos in current_sol:
            if pos not in self.queens:
                self.queens.append(pos)
                break

        self.draw_board()
        self.draw_inventory()
        self.check_status()

    def reset(self):
        self.queens.clear()
        self.valid_solutions = []
        self.solution_index = 0

        self.status.config(text="Board reset")
        self.draw_board()
        self.draw_inventory()

    def check_status(self):
        if len(self.queens) == N:
            self.status.config(text="🎉 Solution Found!")
        else:
            self.status.config(text=f"{len(self.queens)} queens placed")
            