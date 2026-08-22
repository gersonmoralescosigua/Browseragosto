import re

from cssom import CSSRule
from cssom import CSSStyleSheet


class CSSParser:

    def parse(self, source):

        stylesheet = CSSStyleSheet()

        rules = re.findall(
            r'([^{}]+)\{([^{}]+)\}',
            source
        )

        for selector, body in rules:

            selector = selector.strip()

            declarations = {}

            properties = body.split(";")

            for property_text in properties:

                property_text = property_text.strip()

                if not property_text:
                    continue

                if ":" not in property_text:
                    continue

                name, value = property_text.split(":", 1)

                declarations[
                    name.strip()
                ] = value.strip()

            rule = CSSRule(
                selector,
                declarations
            )

            stylesheet.add_rule(rule)

        return stylesheet