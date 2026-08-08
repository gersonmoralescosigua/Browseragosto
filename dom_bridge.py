from dom import Element
from dom import TextNode


class DOMBridge:

    def __init__(self, dom):
        self.dom = dom

    def find_by_id(self, element_id):
        return self._search(self.dom, element_id)

    def _search(self, node, element_id):

        if isinstance(node, Element):

            if node.attributes.get("id") == element_id:
                return node

        for child in node.children:

            result = self._search(child, element_id)

            if result is not None:
                return result

        return None

    def get_text_content(self, element_id):

        element = self.find_by_id(element_id)

        if element is None:
            return None

        text = ""

        for child in element.children:

            if isinstance(child, TextNode):
                text += child.text

        return text

    def set_text_content(self, element_id, new_text):

        element = self.find_by_id(element_id)

        if element is None:
            return False

        element.children = []

        text_node = TextNode(new_text)
        text_node.parent = element

        element.children.append(text_node)

        return True