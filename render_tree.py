class RenderNode:

    def __init__(self, element, style=None):

        self.element = element

        self.style = style or {}

        self.children = []

        # Estos valores se utilizarán
        # posteriormente en Layout
        self.x = 0
        self.y = 0
        self.width = 0
        self.height = 0