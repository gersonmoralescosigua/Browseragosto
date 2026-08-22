from dom import Element
from dom import TextNode

from render_tree import RenderNode


class RenderTreeBuilder:

    def __init__(self, style_resolver):

        self.style_resolver = style_resolver


    def build(self, dom, cssom):

        root = RenderNode(
            element=None,
            style={}
        )

        for child in dom.children:

            render_child = self._build_node(
                child,
                cssom
            )

            if render_child is not None:
                root.children.append(render_child)

        return root


    def _build_node(self, node, cssom):

        # =========================
        # ELEMENTOS
        # =========================

        if isinstance(node, Element):

            style = self.style_resolver.resolve(
                node,
                cssom
            )

            # display: none
            if style.get("display") == "none":
                return None

            render_node = RenderNode(
                element=node,
                style=style
            )

            for child in node.children:

                render_child = self._build_node(
                    child,
                    cssom
                )

                if render_child is not None:
                    render_node.children.append(
                        render_child
                    )

            return render_node


        # =========================
        # TEXTO
        # =========================

        if isinstance(node, TextNode):

            return RenderNode(
                element=node,
                style={}
            )


        return None