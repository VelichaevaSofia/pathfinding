# gui/pathfinding_app.py

import tkinter as tk
from tkinter import messagebox
from model.grid import Grid
from algorithms.a_star import a_star
from config.constants import TerrainType, TERRAIN_COST

class PathfindingApp:
    def __init__(self, width=15, height=10, cell_size=40):
        self.width = width
        self.height = height
        self.cell_size = cell_size
        self.grid = Grid(width, height)
        self.start = None
        self.goal = None
        self.current_tool = "start"

        self.terrain_colors = {
            TerrainType.OBSTACLE: "#333333",  # Чёрный
            TerrainType.ROAD: "#5DADE2",      # Голубой
            TerrainType.GROUND: "#82E0AA",    # Светло-зелёный
            TerrainType.SAND: "#F4D03F",      # Жёлтый
        }
        self.path_color = "#C0392B"           # Тёмно-красный
        self.start_color = "#2ECC71"          # Ярко-зелёный
        self.goal_color = "#E74C3C"           # Ярко-красный

    def run(self):
        self.root = tk.Tk()
        self.root.title("A* Pathfinding with Terrain Types")
        self.root.resizable(False, False)

        # Панель инструментов
        toolbar = tk.Frame(self.root)
        toolbar.pack(side=tk.TOP, fill=tk.X, padx=5, pady=5)

        tk.Label(toolbar, text="Tool:").pack(side=tk.LEFT, padx=(0, 10))

        self.tool_var = tk.StringVar(value="start")
        tools = [
            ("Start", "start"),
            ("Goal", "goal"),
            ("Road", "road"),
            ("Ground", "ground"),
            ("Sand", "sand"),
            ("Obstacle", "obstacle"),
        ]
        for text, val in tools:
            tk.Radiobutton(
                toolbar, text=text, variable=self.tool_var,
                value=val, command=self.on_tool_change
            ).pack(side=tk.LEFT, padx=5)

        self.run_button = tk.Button(toolbar, text="Find Path", command=self.run_a_star)
        self.run_button.pack(side=tk.RIGHT, padx=(10, 0))

        self.status_label = tk.Label(toolbar, text="Click on grid to place Start", fg="blue")
        self.status_label.pack(side=tk.RIGHT, padx=10)

        # Холст
        canvas_width = self.width * self.cell_size
        canvas_height = self.height * self.cell_size
        self.canvas = tk.Canvas(self.root, width=canvas_width, height=canvas_height, bg="white")
        self.canvas.pack(padx=10, pady=10)
        self.canvas.bind("<Button-1>", self.on_canvas_click)

        self.draw_grid()
        self.root.mainloop()

    def on_tool_change(self):
        self.current_tool = self.tool_var.get()
        messages = {
            "start": "Click to set Start position",
            "goal": "Click to set Goal position",
            "road": "Click to set Road",
            "ground": "Click to set Ground",
            "sand": "Click to set Sand",
            "obstacle": "Click to set Obstacle",
        }
        self.status_label.config(text=messages[self.current_tool])

    def on_canvas_click(self, event):
        col = event.x // self.cell_size
        row = event.y // self.cell_size

        if not (0 <= col < self.width and 0 <= row < self.height):
            return

        if self.current_tool == "start":
            self.start = (col, row)
        elif self.current_tool == "goal":
            self.goal = (col, row)
        else:
            mapping = {
                "road": TerrainType.ROAD,
                "ground": TerrainType.GROUND,
                "sand": TerrainType.SAND,
                "obstacle": TerrainType.OBSTACLE,
            }
            self.grid.set_cell(col, row, mapping[self.current_tool])

        self.draw_grid()

    def draw_grid(self):
        self.canvas.delete("all")
        for y in range(self.height):
            for x in range(self.width):
                x1 = x * self.cell_size
                y1 = y * self.cell_size
                x2 = x1 + self.cell_size
                y2 = y1 + self.cell_size

                terrain = self.grid.cells[y][x]
                fill = self.terrain_colors[terrain]
                self.canvas.create_rectangle(x1, y1, x2, y2, fill=fill, outline="#cccccc")

                if self.start == (x, y):
                    self.canvas.create_oval(x1+6, y1+6, x2-6, y2-6, fill=self.start_color, outline="black")
                elif self.goal == (x, y):
                    self.canvas.create_oval(x1+6, y1+6, x2-6, y2-6, fill=self.goal_color, outline="black")

    def run_a_star(self):
        if self.start is None:
            messagebox.showwarning("Warning", "Set a Start point first!")
            return
        if self.goal is None:
            messagebox.showwarning("Warning", "Set a Goal point first!")
            return

        path = a_star(self.grid, self.start, self.goal)
        if path is None:
            messagebox.showerror("Error", "No path found!")
            return

        self.draw_grid()
        # Рисуем путь (без start/goal, чтобы не перекрывать маркеры)
        for x, y in path:
            if (x, y) != self.start and (x, y) != self.goal:
                x1 = x * self.cell_size
                y1 = y * self.cell_size
                x2 = x1 + self.cell_size
                y2 = y1 + self.cell_size
                self.canvas.create_rectangle(x1, y1, x2, y2, fill=self.path_color, outline="#990000")

        total_cost = sum(TERRAIN_COST[self.grid.cells[y][x]] for (x, y) in path[1:])
        steps = len(path) - 1
        self.status_label.config(
            text=f"✅ Path found! Steps: {steps}, Total cost: {total_cost}", fg="green"
        )