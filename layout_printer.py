from dom import Element


def print_layout(node):

    if isinstance(node.element, Element):

        if node.width > 0 or node.height > 0:

            print(
                node.element.tag,
                "x =", node.x,
                "y =", node.y,
                "width =", node.width,
                "height =", node.height
            )

    for child in node.children:
        print_layout(child)