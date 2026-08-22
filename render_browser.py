import tkinter as tk

from painter import Painter


class RenderBrowser:

    def __init__(self):

        self.window = tk.Tk()

        self.window.title(
            "MiniBrowser EDU - CSSOM"
        )

        self.canvas = tk.Canvas(
            self.window,
            width=800,
            height=600,
            bg="white"
        )

        self.canvas.pack(
            fill="both",
            expand=True
        )


    def display(self, render_tree):

        painter = Painter(
            self.canvas
        )

        painter.paint(
            render_tree
        )

        self.window.mainloop()