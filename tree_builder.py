from dom import Document
from dom import Element
from dom import TextNode


class TreeBuilder:

    def build(self, lexer_tokens):

        document = Document()

        stack = [document]

        for token in lexer_tokens:

            if token.token_type == "OPEN_TAG":

                element = Element(
                    token.tag,
                    token.attributes
                )

                element.parent = stack[-1]

                stack[-1].children.append(element)

                stack.append(element)

            elif token.token_type == "TEXT":

                text = TextNode(token.text)

                text.parent = stack[-1]

                stack[-1].children.append(text)

            elif token.token_type == "CLOSE_TAG":

                stack.pop()

        return document