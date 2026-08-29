from dom import Document
from dom import Element
from dom import TextNode


class TreeBuilder:

    def build(self, lexer_tokens):

        document = Document()

        stack = [document]

        void_elements = {
            "link",
            "meta",
            "input",
            "img",
            "br",
            "hr"
        }

        for token in lexer_tokens:

            # =========================
            # OPEN TAG
            # =========================

            if token.token_type == "OPEN_TAG":

                # Ignorar DOCTYPE
                if token.tag.lower() == "!doctype":
                    continue

                element = Element(
                    token.tag,
                    token.attributes
                )

                element.parent = stack[-1]

                stack[-1].children.append(
                    element
                )

                # Los void elements no entran
                # a la pila
                if token.tag.lower() not in void_elements:

                    stack.append(
                        element
                    )


            # =========================
            # TEXT
            # =========================

            elif token.token_type == "TEXT":

                text = TextNode(
                    token.text
                )

                text.parent = stack[-1]

                stack[-1].children.append(
                    text
                )


            # =========================
            # CLOSE TAG
            # =========================

            elif token.token_type == "CLOSE_TAG":

                if len(stack) > 1:
                    stack.pop()


        return document