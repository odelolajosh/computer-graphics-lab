# import time
# import tkinter as tk


# class GridVisualizer:
#     def __init__(
#         self, title="DDA Visualizer", width=30, height=20, pixel_size=25, delay=0.05
#     ):
#         """
#         Initializes the GUI window immediately.
#         """
#         self.root = tk.Tk()
#         self.root.title(title)

#         # Configuration
#         self.grid_width = width
#         self.grid_height = height
#         self.pixel_size = pixel_size
#         self.delay = delay
#         self.rects = {}  # Map (x,y) -> canvas_id

#         # Setup UI
#         self._setup_canvas()

#         # Force the window to appear immediately
#         self.root.update()

#     def _setup_canvas(self):
#         w_pixels = self.grid_width * self.pixel_size
#         h_pixels = self.grid_height * self.pixel_size

#         # Status Label
#         self.status_var = tk.StringVar()
#         self.status_var.set("Initializing...")
#         lbl = tk.Label(
#             self.root, textvariable=self.status_var, fg="blue", font=("Arial", 10)
#         )
#         lbl.pack(side=tk.BOTTOM, pady=5)

#         # Main Canvas
#         self.canvas = tk.Canvas(
#             self.root, width=w_pixels, height=h_pixels, bg="#f0f0f0"
#         )
#         self.canvas.pack(padx=10, pady=10)

#         # Draw the initial empty grid
#         for y in range(self.grid_height):
#             for x in range(self.grid_width):
#                 x1, y1 = x * self.pixel_size, y * self.pixel_size
#                 x2, y2 = x1 + self.pixel_size, y1 + self.pixel_size

#                 rect_id = self.canvas.create_rectangle(
#                     x1, y1, x2, y2, outline="#d0d0d0", fill="white"
#                 )
#                 self.rects[(x, y)] = rect_id

#                 # Draw coordinates text on axes
#                 if x == 0 or y == 0:
#                     self.canvas.create_text(
#                         x1 + 10,
#                         y1 + 10,
#                         text=f"{x},{y}",
#                         font=("Arial", 6),
#                         fill="gray",
#                     )

#     def init_grid(self, start_point=None, end_point=None):
#         """
#         Clears the grid and marks the start/end points if provided.
#         start_point: tuple (x, y)
#         end_point: tuple (x, y)
#         """
#         self.status_var.set("Running Algorithm...")

#         # Reset all pixels to white
#         for rect_id in self.rects.values():
#             self.canvas.itemconfig(rect_id, fill="white")

#         # visually mark the start and end logic (optional, but helpful)
#         if start_point:
#             self._highlight_special(start_point, "#aaffaa", "S")  # Light Green
#         if end_point:
#             self._highlight_special(end_point, "#ffaaaa", "E")  # Light Red

#         self.root.update()

#     def paint(self, x, y, color="#3498db"):
#         """
#         Paints a pixel at (x,y) and updates the window immediately.
#         """
#         grid_x, grid_y = round(x), round(y)

#         if (grid_x, grid_y) in self.rects:
#             try:
#                 # Color the pixel
#                 self.canvas.itemconfig(self.rects[(grid_x, grid_y)], fill=color)

#                 # Update the GUI event loop so the change appears NOW
#                 self.root.update()

#                 # Wait a tiny bit for animation effect
#                 time.sleep(self.delay)
#             except tk.TclError:
#                 # This happens if you close the window while the loop is running
#                 print("Window closed, stopping animation.")
#                 exit()

#     def finalize(self):
#         """
#         Keeps the window open after the algorithm finishes.
#         """
#         self.status_var.set("Finished.")
#         print("Algorithm finished. Close the window to exit script.")
#         self.root.mainloop()

#     def _highlight_special(self, point, color, text):
#         x, y = point
#         if (x, y) in self.rects:
#             self.canvas.itemconfig(self.rects[(x, y)], fill=color)
#             # Add a little label
#             px, py = x * self.pixel_size + 12, y * self.pixel_size + 12
#             self.canvas.create_text(px, py, text=text, font=("Arial", 8, "bold"))


# # ==========================================
# #  DDA ALGORITHM IMPLEMENTATION
# # ==========================================


# def dda_line(x1, y1, x2, y2):
#     # 1. Initialize the Visualizer
#     # delay=0.1 makes the animation slower so you can see it clearly
#     g = GridVisualizer(title=f"DDA Demo: ({x1},{y1}) to ({x2},{y2})", delay=0.1)
#     g.init_grid((x1, y1), (x2, y2))

#     print(f"Starting DDA from ({x1},{y1}) to ({x2},{y2})...")

#     # 2. DDA Math Logic
#     dx = x2 - x1
#     dy = y2 - y1

#     # Calculate steps required for generating pixels
#     if abs(dx) > abs(dy):
#         steps = abs(dx)
#     else:
#         steps = abs(dy)

#     # Calculate increment in x & y for each step
#     # Avoid division by zero if start == end
#     if steps == 0:
#         x_inc = 0
#         y_inc = 0
#     else:
#         x_inc = dx / steps
#         y_inc = dy / steps

#     current_x = x1
#     current_y = y1

#     # 3. The Loop
#     for i in range(steps + 1):
#         # Paint the pixel at rounded coordinates
#         g.paint(current_x, current_y)

#         # Debug output
#         print(
#             f"Step {i}: x={current_x:.2f}, y={current_y:.2f} -> Plotting ({round(current_x)}, {round(current_y)})"
#         )

#         # Increment for next step
#         current_x += x_inc
#         current_y += y_inc

#     # 4. Keep window open
#     g.finalize()


# # ==========================================
# #  MAIN EXECUTION
# # ==========================================
# if __name__ == "__main__":
#     # You can change these coordinates to test different slopes!

#     # Example 1: Gentle positive slope
#     dda_line(2, 2, 25, 12)

#     # Example 2: Steep slope (Uncomment to test)
#     # dda_line(5, 2, 10, 18)

#     # Example 3: Negative slope (Uncomment to test)
#     # dda_line(5, 18, 25, 5)


import time
import tkinter as tk


class GridVisualizer:
    def __init__(
        self, title="DDA Visualizer", width=30, height=20, pixel_size=25, delay=0.05
    ):
        """
        Initializes the GUI window immediately.
        """
        self.root = tk.Tk()
        self.root.title(title)

        # Configuration
        self.grid_width = width
        self.grid_height = height
        self.pixel_size = pixel_size
        self.delay = delay
        self.rects = {}  # Map (x,y) -> canvas_id

        # Setup UI
        self._setup_canvas()

        # Force the window to appear immediately
        self.root.update()

    def _setup_canvas(self):
        w_pixels = self.grid_width * self.pixel_size
        h_pixels = self.grid_height * self.pixel_size

        # Status Label
        self.status_var = tk.StringVar()
        self.status_var.set("Initializing...")
        lbl = tk.Label(
            self.root, textvariable=self.status_var, fg="blue", font=("Arial", 10)
        )
        lbl.pack(side=tk.BOTTOM, pady=5)

        # Main Canvas
        self.canvas = tk.Canvas(
            self.root, width=w_pixels, height=h_pixels, bg="#f0f0f0"
        )
        self.canvas.pack(padx=10, pady=10)

        # Draw the grid
        # We loop through PHYSICAL screen coordinates (rows and cols)
        for r in range(self.grid_height):  # r is physical row (0 is top)
            for c in range(self.grid_width):  # c is physical col (0 is left)
                # Calculate pixel bounds
                x1 = c * self.pixel_size
                y1 = r * self.pixel_size
                x2 = x1 + self.pixel_size
                y2 = y1 + self.pixel_size

                # --- CARTESIAN MAPPING ---
                # Logical X is same as physical column
                lx = c
                # Logical Y is flipped: Physical Row 0 is Max Y, Bottom Row is Y=0
                ly = self.grid_height - 1 - r

                # Create the visual rectangle
                rect_id = self.canvas.create_rectangle(
                    x1, y1, x2, y2, outline="#d0d0d0", fill="white"
                )

                # Key Magic: We store the rect ID using its LOGICAL (Cartesian) coordinate
                # This means paint(x,y) will automatically find the right physical box
                self.rects[(lx, ly)] = rect_id

                # Draw coordinates text on axes
                # We label the Y axis (where lx=0) and X axis (where ly=0)
                if lx == 0:
                    self.canvas.create_text(
                        x1 + 10, y1 + 10, text=str(ly), font=("Arial", 8), fill="gray"
                    )
                elif ly == 0:
                    self.canvas.create_text(
                        x1 + 10, y1 + 10, text=str(lx), font=("Arial", 8), fill="gray"
                    )

    def init_grid(self, start_point=None, end_point=None):
        """
        Clears the grid and marks the start/end points if provided.
        start_point: tuple (x, y)
        end_point: tuple (x, y)
        """
        self.status_var.set("Running Algorithm...")

        # Reset all pixels to white
        for rect_id in self.rects.values():
            self.canvas.itemconfig(rect_id, fill="white")

        # visually mark the start and end logic (optional, but helpful)
        if start_point:
            self._highlight_special(start_point, "#aaffaa", "S")  # Light Green
        if end_point:
            self._highlight_special(end_point, "#ffaaaa", "E")  # Light Red

        self.root.update()

    def paint(self, x, y, color="#3498db"):
        """
        Paints a pixel at (x,y) and updates the window immediately.
        """
        grid_x, grid_y = round(x), round(y)

        # Because we mapped self.rects using Cartesian keys in _setup_canvas,
        # we don't need to change any logic here!
        if (grid_x, grid_y) in self.rects:
            try:
                # Color the pixel
                self.canvas.itemconfig(self.rects[(grid_x, grid_y)], fill=color)

                # Update the GUI event loop so the change appears NOW
                self.root.update()

                # Wait a tiny bit for animation effect
                time.sleep(self.delay)
            except tk.TclError:
                # This happens if you close the window while the loop is running
                print("Window closed, stopping animation.")
                exit()

    def finalize(self):
        """
        Keeps the window open after the algorithm finishes.
        """
        self.status_var.set("Finished.")
        print("Algorithm finished. Close the window to exit script.")
        self.root.mainloop()

    def _highlight_special(self, point, color, text):
        x, y = point
        if (x, y) in self.rects:
            self.canvas.itemconfig(self.rects[(x, y)], fill=color)
            # Add a little label
            # We need to calculate physical center for text placement
            # But since we have the rect_id, we can cheat and get coords from canvas
            coords = self.canvas.coords(self.rects[(x, y)])
            px = coords[0] + 12
            py = coords[1] + 12
            self.canvas.create_text(px, py, text=text, font=("Arial", 8, "bold"))
