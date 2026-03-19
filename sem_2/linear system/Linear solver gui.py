import tkinter as tk
from tkinter import messagebox


def gaussian_solve(a, n):
    # make a deep copy so we don't mutate caller's data
    m = [list(map(float, row)) for row in a]
    # forward elimination
    for i in range(n):
        # simple pivot check
        if abs(m[i][i]) < 1e-12:
            raise ZeroDivisionError(f"Division by zero detected at row {i}")
        for j in range(i + 1, n):
            ratio = m[j][i] / m[i][i]
            for k in range(i, n + 1):
                m[j][k] = m[j][k] - ratio * m[i][k]

    # back substitution
    x = [0.0] * n
    x[n - 1] = m[n - 1][n] / m[n - 1][n - 1]
    for i in range(n - 2, -1, -1):
        x[i] = m[i][n]
        for j in range(i + 1, n):
            x[i] = x[i] - m[i][j] * x[j]
        x[i] = x[i] / m[i][i]
    return x


class GaussGUI(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title('Gaussian Elimination — Augmented Matrix Solver')
        self.entries = []

        top = tk.Frame(self)
        top.pack(padx=8, pady=8)

        tk.Label(top, text='Number of unknowns (n):').grid(row=0, column=0, sticky='w')
        self.n_var = tk.StringVar(value='3')
        tk.Entry(top, textvariable=self.n_var, width=5).grid(row=0, column=1, sticky='w')
        tk.Button(top, text='Create matrix', command=self.create_matrix).grid(row=0, column=2, padx=6)

        self.matrix_frame = tk.Frame(self)
        self.matrix_frame.pack(padx=8, pady=(0, 8))

        btn_frame = tk.Frame(self)
        btn_frame.pack(padx=8, pady=(0, 8))
        tk.Button(btn_frame, text='Solve', command=self.on_solve).pack(side='left')
        tk.Button(btn_frame, text='Clear', command=self.clear_matrix).pack(side='left', padx=6)

        self.result_text = tk.Text(self, height=6, width=50)
        self.result_text.pack(padx=8, pady=(0, 8))

        self.create_matrix()

    def clear_matrix(self):
        for row in self.entries:
            for e in row:
                e.delete(0, tk.END)
        self.result_text.delete('1.0', tk.END)

    def create_matrix(self):
        # remove previous widgets
        for widget in self.matrix_frame.winfo_children():
            widget.destroy()
        try:
            n = int(self.n_var.get())
            if n <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror('Invalid n', 'Please enter a positive integer for n')
            return

        self.entries = []
        for i in range(n):
            row_entries = []
            for j in range(n + 1):
                e = tk.Entry(self.matrix_frame, width=8)
                e.grid(row=i, column=j, padx=2, pady=2)
                e.insert(0, '0')
                row_entries.append(e)
            self.entries.append(row_entries)

    def on_solve(self):
        try:
            n = int(self.n_var.get())
        except ValueError:
            messagebox.showerror('Invalid n', 'Please enter a valid integer for n')
            return

        a = []
        try:
            for i in range(n):
                row = []
                for j in range(n + 1):
                    val = float(self.entries[i][j].get())
                    row.append(val)
                a.append(row)
        except Exception:
            messagebox.showerror('Invalid entry', 'Please ensure all matrix entries are numeric')
            return

        try:
            x = gaussian_solve(a, n)
        except ZeroDivisionError as e:
            messagebox.showerror('Numerical error', str(e))
            return
        except Exception as e:
            messagebox.showerror('Error', str(e))
            return

        self.result_text.delete('1.0', tk.END)
        self.result_text.insert(tk.END, 'Required solution is:\n')
        for i, xi in enumerate(x):
            self.result_text.insert(tk.END, f'X{i} = {xi:.6f}\n')


if __name__ == '__main__':
    app = GaussGUI()
    app.mainloop()
