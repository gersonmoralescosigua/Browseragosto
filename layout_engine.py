from dom import Element
from dom import TextNode


class LayoutEngine:

    def __init__(self, width=800, height=600):

        self.viewport_width = width
        self.viewport_height = height


    def layout(self, render_tree):

        current_y = 20

        for child in render_tree.children:

            current_y = self._layout_node(
                child,
                0,
                current_y,
                self.viewport_width
            )


    def _layout_node(
        self,
        node,
        x,
        y,
        available_width
    ):

        # =========================
        # ROOT ARTIFICIAL
        # =========================

        if node.element is None:

            current_y = y

            for child in node.children:

                current_y = self._layout_node(
                    child,
                    x,
                    current_y,
                    available_width
                )

            return current_y


        # =========================
        # TEXT NODE
        # =========================

        if isinstance(node.element, TextNode):

            font_size = self._font_size(
                node.style.get(
                    "font-size",
                    "16px"
                )
            )

            node.x = x
            node.y = y
            node.width = available_width
            node.height = font_size

            return y + node.height


        # =========================
        # ELEMENT
        # =========================

        if isinstance(node.element, Element):

            tag = node.element.tag

            node.x = x
            node.y = y
            node.width = available_width


            # =========================
            # BODY
            # =========================

            if tag == "body":

                node.x = 0
                node.y = 0

                node.width = (
                    self.viewport_width
                )

                node.height = (
                    self.viewport_height
                )

                current_y = 20

                for child in node.children:

                    current_y = self._layout_node(
                        child,
                        20,
                        current_y,
                        self.viewport_width - 40
                    )

                return self.viewport_height


            # =========================
            # H1 Y P
            # =========================

            if tag in ["h1", "p"]:

                font_size = self._font_size(
                    node.style.get(
                        "font-size",
                        "16px"
                    )
                )

                node.height = (
                    font_size + 10
                )


            # =========================
            # BUTTON
            # =========================

            elif tag == "button":

                font_size = self._font_size(
                    node.style.get(
                        "font-size",
                        "16px"
                    )
                )

                node.width = 120

                node.height = max(
                    40,
                    font_size + 20
                )


            # =========================
            # OTROS
            # =========================

            else:

                node.height = 0


            # Textos internos

            for child in node.children:

                if isinstance(
                    child.element,
                    TextNode
                ):

                    child.style = node.style.copy()

                    child.x = node.x
                    child.y = node.y
                    child.width = node.width
                    child.height = node.height


            # Elementos que ocupan espacio

            if node.height > 0:

                return (
                    y +
                    node.height +
                    10
                )


            # Contenedores

            current_y = y

            for child in node.children:

                current_y = self._layout_node(
                    child,
                    x,
                    current_y,
                    available_width
                )

            return current_y


    def _font_size(self, value):

        if isinstance(value, int):
            return value

        value = str(value).replace(
            "px",
            ""
        )

        return int(value)