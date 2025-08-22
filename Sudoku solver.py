#Sudoku solver

import tkinter as tk

class SudokuGUI:
    def __init__(self, master):
        self.master = master
        master.title("Sudoku Solver")

        self.entries = [[None for _ in range(9)] for _ in range(9)]
        self.original_cells = [[False for _ in range(9)] for _ in range(9)]


        self.grid_frame = tk.Frame(master, bg='black')
        self.grid_frame.grid(row=0, column=0, padx=10, pady=10)

        for i in range(9):
            for j in range(9):
                cell_frame = tk.Frame(
                    self.grid_frame,
                    highlightbackground="black",
                    highlightcolor="black",
                    bd=0
                )
                cell_frame.grid(
                    row=i, 
                    column=j, 
                    padx=(3 if (j+2) %3 else 1), 
                    pady=(3 if (i+2) %3 else 1)
                )

                entry = tk.Entry(cell_frame, width=2, font=('Arial', 18), justify='center', bd=0, relief='flat')
                entry.pack(expand = True)
                self.entries[i][j] = entry

        self.solve_button = tk.Button(master, text="Solve", command=self.get_grid)
        self.solve_button.grid(row=1, column=0, pady=(0, 10))

    def get_grid(self):
        grid = []
        for i in range(9):
            row = []
            for j in range(9):
                val = self.entries[i][j].get()
                if val.isdigit() and int(val) != 0:
                    row.append(int(val))
                    self.original_cells[i][j] = True  # Mark as original
                else:
                    row.append(0)
                    self.original_cells[i][j] = False
            grid.append(row)

        print("Input grid:")
        for r in grid:
            print(r)

        run_logic(grid, self.entries, self)
        

def get_possibilities(board):
    possibilities = [[set() for _ in range(9)] for _ in range(9)]
    for r in range(9):
        row_vals = set(board[r])
        for c in range(9):
            if board[r][c] != 0:
                possibilities[r][c] = set()
                continue
            col_vals = {board[i][c] for i in range(9)}
            br, bc = 3 * (r // 3), 3 * (c // 3)
            box_vals = {board[i][j] for i in range(br, br+3) for j in range(bc, bc+3)}
            used = row_vals | col_vals | box_vals
            possibilities[r][c] = {d for d in range(1, 10) if d not in used}
    return possibilities



##NAKED SINGLE METHOD
def naked_single(grid, entries, gui):
    changed_any = False
    while True:
        changed = False
        pos = get_possibilities(grid)
        for r in range(9):
            for c in range(9):
                if grid[r][c] == 0 and len(pos[r][c]) == 1:
                    grid[r][c] = next(iter(pos[r][c]))
                    changed = True
                    changed_any = True
        if not changed:
            break

    for r in range(9):
        for c in range(9):
            entries[r][c].delete(0, 'end')
            if grid[r][c] != 0:
                entries[r][c].insert(0, str(grid[r][c]))
                entries[r][c].config(fg=('black' if gui.original_cells[r][c] else 'red'))

    print("\nAfter Naked Singles:")
    for row in grid:
        print(row)

        return changed_any
    



##DEF HIDDEN SINGLES
def hidden_singles(grid, entries, gui):
    changed = False

    pos = get_possibilities(grid)
    for r in range(9):
        counts = {d: [] for d in range(1, 10)}
        for c in range(9):
            for d in pos[r][c]:
                counts[d].append((r, c))
        for d, cells in counts.items():
            if len(cells) == 1:
                rr, cc = cells[0]
                if grid[rr][cc] == 0:
                    grid[rr][cc] = d
                    changed = True

   
    if changed:
        pos = get_possibilities(grid)
    for c in range(9):
        counts = {d: [] for d in range(1, 10)}
        for r in range(9):
            for d in pos[r][c]:
                counts[d].append((r, c))
        for d, cells in counts.items():
            if len(cells) == 1:
                rr, cc = cells[0]
                if grid[rr][cc] == 0:
                    grid[rr][cc] = d
                    changed = True

    if changed:
        pos = get_possibilities(grid)
    for br in range(0, 9, 3):
        for bc in range(0, 9, 3):
            counts = {d: [] for d in range(1, 10)}
            for i in range(3):
                for j in range(3):
                    r, c = br + i, bc + j
                    for d in pos[r][c]:
                        counts[d].append((r, c))
            for d, cells in counts.items():
                if len(cells) == 1:
                    rr, cc = cells[0]
                    if grid[rr][cc] == 0:
                        grid[rr][cc] = d
                        changed = True

    if changed:
        for r in range(9):
            for c in range(9):
                entries[r][c].delete(0, 'end')
                if grid[r][c] != 0:
                    entries[r][c].insert(0, str(grid[r][c]))
                    entries[r][c].config(fg=('black' if gui.original_cells[r][c] else 'blue'))
    return changed



def run_logic(grid, entries, gui):
    """Run each logical method until no further progress."""
    while True:
        progress = False
        if naked_single(grid, entries, gui):
            progress = True
        if hidden_singles(grid, entries, gui):
            progress = True
        if not progress:
            break


if __name__ == "__main__":
    root = tk.Tk()
    gui = SudokuGUI(root)
    root.mainloop()