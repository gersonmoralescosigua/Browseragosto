class CSSRule:

    def __init__(self, selector, declarations):
        self.selector = selector
        self.declarations = declarations


class CSSStyleSheet:

    def __init__(self):
        self.rules = []

    def add_rule(self, rule):
        self.rules.append(rule)