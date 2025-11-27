from grid_visualizer import GridVisualizer


def Bresenham(x1, y1, x2, y2):
    g = GridVisualizer(title=f"DDA Demo: ({x1},{y1}) to ({x2},{y2})", delay=0.1)
    g.init_grid((x1, y1), (x2, y2))

    # Your implementation
    # Use g.paint(x, y) to paint the pixel at (x, y)

    g.finalize()


if __name__ == "__main__":
    x1, y1 = 0, 1
    x2, y2 = 5, 5
    Bresenham(x1, y1, x2, y2)
