import tkinter as tk

from dom import Element
from dom import TextNode


class Painter:

    def __init__(self, canvas):
        self.canvas = canvas


    def paint(self, render_tree):

        self.canvas.delete("all")

        self._paint_node(render_tree)


    def _paint_node(self, node):

        if isinstance(node.element, Element):

            tag = node.element.tag

            # BODY
            if tag == "body":

                background = node.style.get(
                    "background-color",
                    "white"
                )

                self.canvas.configure(
                    bg=background
                )


            # ELEMENTOS CON TEXTO
            if tag in ["h1", "p"]:

                self._paint_text_element(node)


            # BUTTON
            elif tag == "button":

                self._paint_button(node)


        for child in node.children:

            self._paint_node(child)


    def _get_text(self, node):

        text = ""

        for child in node.children:

            if isinstance(child.element, TextNode):
                text += child.element.text

        return text


    def _paint_text_element(self, node):

        text = self._get_text(node)

        color = node.style.get(
            "color",
            "black"
        )

        font_size = self._font_size(
            node.style.get(
                "font-size",
                "16px"
            )
        )

        self.canvas.create_text(
            node.x,
            node.y,
            text=text,
            anchor="nw",
            fill=color,
            font=("Arial", font_size)
        )


    def _paint_button(self, node):

        background = node.style.get(
            "background-color",
            "lightgray"
        )

        color = node.style.get(
            "color",
            "black"
        )

        font_size = self._font_size(
            node.style.get(
                "font-size",
                "16px"
            )
        )

        self.canvas.create_rectangle(
            node.x,
            node.y,
            node.x + node.width,
            node.y + node.height,
            fill=background
        )

        self.canvas.create_text(
            node.x + node.width / 2,
            node.y + node.height / 2,
            text=self._get_text(node),
            fill=color,
            font=("Arial", font_size)
        )


    def _font_size(self, value):

        if isinstance(value, int):
            return value

        value = str(value).replace(
            "px",
            ""
        )

        return int(value)