import random
import tkinter as tk


class GameOfLifeGUI:
    def __init__(self, root, rows=30, cols=40, cell_size=20):
        self.root = root
        self.root.title("Conway's Game of Life")

        self.rows = rows
        self.cols = cols
        self.cell_size = cell_size
        self.is_running = False

        # Initialize an empty grid
        self.grid = [[0 for _ in range(cols)] for _ in range(rows)]

        self.setup_ui()
        self.draw_grid()

    def setup_ui(self):
        """Sets up the buttons and the drawing canvas."""
        # Control Panel
        control_frame = tk.Frame(self.root)
        control_frame.pack(pady=5)

        self.btn_start = tk.Button(control_frame, text="Start", command=self.start_sim)
        self.btn_start.grid(row=0, column=0, padx=5)

        self.btn_stop = tk.Button(control_frame, text="Stop", command=self.stop_sim)
        self.btn_stop.grid(row=0, column=1, padx=5)

        self.btn_clear = tk.Button(control_frame, text="Clear", command=self.clear_grid)
        self.btn_clear.grid(row=0, column=2, padx=5)

        self.btn_random = tk.Button(
            control_frame, text="Randomize", command=self.randomize_grid
        )
        self.btn_random.grid(row=0, column=3, padx=5)

        # Canvas for drawing the grid
        canvas_width = self.cols * self.cell_size
        canvas_height = self.rows * self.cell_size
        self.canvas = tk.Canvas(
            self.root, width=canvas_width, height=canvas_height, bg="white"
        )
        self.canvas.pack(padx=10, pady=10)

        # Bind mouse clicks to toggle cells on the canvas
        self.canvas.bind("<Button-1>", self.toggle_cell)
        self.canvas.bind(
            "<B1-Motion>", self.toggle_cell
        )  # Allows clicking and dragging to draw

    def draw_grid(self):
        """Draws the current state of the grid onto the canvas."""
        self.canvas.delete("all")

        # ITERATION DEMONSTRATION:
        # We iterate over the entire 2D grid to draw the visual representation.
        for r in range(self.rows):
            for c in range(self.cols):
                if self.grid[r][c] == 1:
                    x1 = c * self.cell_size
                    y1 = r * self.cell_size
                    x2 = x1 + self.cell_size
                    y2 = y1 + self.cell_size

                    # Draw a black square for alive cells
                    self.canvas.create_rectangle(
                        x1, y1, x2, y2, fill="black", outline="gray"
                    )
                else:
                    # Draw subtle grid lines for dead cells
                    x1 = c * self.cell_size
                    y1 = r * self.cell_size
                    x2 = x1 + self.cell_size
                    y2 = y1 + self.cell_size
                    self.canvas.create_rectangle(
                        x1, y1, x2, y2, fill="white", outline="lightgray"
                    )

    def toggle_cell(self, event):
        """Allows the user to click the canvas to flip a cell between alive/dead."""
        # Calculate which grid coordinate was clicked
        c = event.x // self.cell_size
        r = event.y // self.cell_size

        # Make sure the click is within the grid bounds
        if 0 <= r < self.rows and 0 <= c < self.cols:
            self.grid[r][c] = 1  # Set cell to alive when clicked/dragged
            self.draw_grid()

    def clear_grid(self):
        """Stops the simulation and clears the board."""
        self.stop_sim()
        self.grid = [[0 for _ in range(self.cols)] for _ in range(self.rows)]
        self.draw_grid()

    def randomize_grid(self):
        """Stops the simulation and fills the board with random cells."""
        self.stop_sim()
        # ITERATION DEMONSTRATION: Populating a random grid
        for r in range(self.rows):
            for c in range(self.cols):
                self.grid[r][c] = random.choice([0, 1])
        self.draw_grid()

    def start_sim(self):
        """Starts the animation loop."""
        if not self.is_running:
            self.is_running = True
            self.update_generation()

    def stop_sim(self):
        """Pauses the animation loop."""
        self.is_running = False

    def update_generation(self):
        """Calculates the next generation and schedules the next frame."""
        if not self.is_running:
            return

        next_grid = [[0 for _ in range(self.cols)] for _ in range(self.rows)]

        # ITERATION DEMONSTRATION:
        # Applying Conway's rules by iterating through every cell and its neighbors.
        for r in range(self.rows):
            for c in range(self.cols):
                live_neighbors = 0

                # Check the 3x3 window
                for i in [-1, 0, 1]:
                    for j in [-1, 0, 1]:
                        if i == 0 and j == 0:
                            continue
                        if 0 <= r + i < self.rows and 0 <= c + j < self.cols:
                            live_neighbors += self.grid[r + i][c + j]

                # Game of Life Rules
                if self.grid[r][c] == 1:
                    if live_neighbors < 2 or live_neighbors > 3:
                        next_grid[r][c] = 0
                    else:
                        next_grid[r][c] = 1
                else:
                    if live_neighbors == 3:
                        next_grid[r][c] = 1

        self.grid = next_grid
        self.draw_grid()

        # Instead of a 'while' loop, GUIs use a schedule-after timer to iterate frames.
        # This calls 'update_generation' again in 100 milliseconds.
        self.root.after(100, self.update_generation)


if __name__ == "__main__":
    # Create the main window and start the Tkinter event loop
    root = tk.Tk()
    app = GameOfLifeGUI(root)
    root.mainloop()
