import tkinter as tk
from tkinter import messagebox, font
import numpy as np


BG = '#C0C0C0'
INSET = '#E8E8E8'
TITLE_BG = '#000080'
TITLE_FG = '#FFFFFF'


class Solver(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title('Linear Solver')
        self.configure(bg=BG)
        self.resizable(False, False)

        self.mono = font.Font(family='Courier', size=10)

        # faux title bar
        title = tk.Frame(self, bg=TITLE_BG, relief='raised', bd=2)
        title.pack(fill='x', padx=6, pady=(6, 4))
        tk.Label(title, text='  Linear Solver', bg=TITLE_BG, fg=TITLE_FG, font=self.mono).pack(side='left')

        controls = tk.Frame(self, bg=BG)
        controls.pack(padx=8, pady=6)

        tk.Label(controls, text='Matrix size:', bg=BG, font=self.mono).grid(row=0, column=0, sticky='w')
        self.size_var = tk.IntVar(value=3)
        self.size_spin = tk.Spinbox(controls, from_=2, to=6, width=4, textvariable=self.size_var, font=self.mono)
        self.size_spin.grid(row=0, column=1, padx=(6, 12))

        create_btn = tk.Button(controls, text='Create', command=self.create_grid, relief='raised', font=self.mono)
        create_btn.grid(row=0, column=2, padx=6)

        # streamlined controls (example filler removed)
        solve_btn = tk.Button(controls, text='Solve', command=self.solve, bg=INSET, font=self.mono, bd=2, relief='raised')
        solve_btn.grid(row=0, column=3, padx=8, pady=2)

        clear_btn = tk.Button(controls, text='Clear', command=self.clear, font=self.mono, bd=2, relief='raised')
        clear_btn.grid(row=0, column=4, padx=8, pady=2)

        self.grid_frame = tk.Frame(self, bg=BG, relief='groove', bd=2)
        self.grid_frame.pack(padx=8, pady=(0, 8))

        self.entries = []
        self.b_entries = []
        self.result_labels = []

        self.create_grid()

    def create_grid(self):
        for w in self.grid_frame.winfo_children():
            w.destroy()
        self.entries = []
        self.b_entries = []
        self.result_labels = []

        n = max(2, min(6, int(self.size_var.get())))

        tk.Label(self.grid_frame, text='A (coefficients)', bg=BG, font=self.mono).grid(row=0, column=0, columnspan=n)
        tk.Label(self.grid_frame, text='b (RHS)', bg=BG, font=self.mono).grid(row=0, column=n+1)

        for i in range(n):
            row_entries = []
            for j in range(n):
                e = tk.Entry(self.grid_frame, width=8, font=self.mono, relief='sunken', bg='#FFFFFF', bd=2)
                e.grid(row=i+1, column=j, padx=4, pady=4)
                e.insert(0, '0')
                row_entries.append(e)
            self.entries.append(row_entries)

            eb = tk.Entry(self.grid_frame, width=8, font=self.mono, relief='sunken', bg='#FFFFFF', bd=2)
            eb.grid(row=i+1, column=n+1, padx=(12,4), pady=4)
            eb.insert(0, '0')
            self.b_entries.append(eb)

            res = tk.Label(self.grid_frame, text=' ', bg=BG, font=self.mono, width=12, anchor='w')
            res.grid(row=i+1, column=n+2, padx=(8,4))
            self.result_labels.append(res)

    def read_matrix(self):
        try:
            A = np.array([[float(e.get()) for e in row] for row in self.entries], dtype=float)
            b = np.array([float(e.get()) for e in self.b_entries], dtype=float)
            return A, b
        except ValueError:
            messagebox.showerror('Input error', 'Please enter valid numbers in all fields.')
            return None, None

    def solve(self):
        A, b = self.read_matrix()
        if A is None:
            return
        try:
            x = np.linalg.solve(A, b)
        except np.linalg.LinAlgError as err:
            messagebox.showerror('Linear algebra error', str(err))
            return
        for i, val in enumerate(x):
            self.result_labels[i].configure(text=f'x{i+1} = {val:.6g}')

    def clear(self):
        for row in self.entries:
            for e in row:
                e.delete(0, 'end')
                e.insert(0, '0')
        for e in self.b_entries:
            e.delete(0, 'end')
            e.insert(0, '0')
        for r in self.result_labels:
            r.configure(text=' ')

    # example filler removed to keep UI focused and professional


if __name__ == '__main__':
    app = Solver()
    app.mainloop()
