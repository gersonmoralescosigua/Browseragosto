from dom import Document
from dom import Element
from dom import TextNode


def print_tree(node, level=0):

    espacio = "    " * level

    if isinstance(node, Document):
        print(espacio + "Document")

    elif isinstance(node, Element):

        if node.attributes:
            print(
                espacio +
                node.tag +
                " " +
                str(node.attributes)
            )
        else:
            print(espacio + node.tag)

    elif isinstance(node, TextNode):
        print(espacio + '"' + node.text + '"')

    for child in node.children:
        print_tree(child, level + 1)