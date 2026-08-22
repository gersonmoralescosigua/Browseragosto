class Node:

    def __init__(self):
        self.parent = None
        self.children = []


class Document(Node):

    def __init__(self):
        super().__init__()
        self.type = "Document"


class Element(Node):

    def __init__(self, tag, attributes=None):
        super().__init__()
        self.tag = tag
        self.attributes = attributes or {}

        self.style = {}


class TextNode(Node):

    def __init__(self, text):
        super().__init__()
        self.text = text