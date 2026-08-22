from dom import Element
from dom import TextNode


def print_render_tree(node, level=0):

    espacio = "    " * level

    if node.element is None:

        print(
            espacio +
            "RenderTree"
        )

    elif isinstance(node.element, Element):

        print(
            espacio +
            node.element.tag +
            " " +
            str(node.style)
        )

    elif isinstance(node.element, TextNode):

        print(
            espacio +
            '"' +
            node.element.text +
            '"'
        )

    for child in node.children:

        print_render_tree(
            child,
            level + 1
        )