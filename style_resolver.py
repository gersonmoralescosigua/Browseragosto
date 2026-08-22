from selector_matcher import SelectorMatcher


class StyleResolver:

    def __init__(self):

        self.matcher = SelectorMatcher()


    def get_specificity(self, selector):

        if selector.startswith("#"):
            return 100

        if selector.startswith("."):
            return 10

        return 1


    def resolve(self, element, cssom):

        computed_style = {}

        applied_specificity = {}


        # =========================
        # REGLAS DEL CSSOM
        # =========================

        for rule in cssom.rules:

            if not self.matcher.matches(
                element,
                rule.selector
            ):
                continue


            specificity = self.get_specificity(
                rule.selector
            )


            for property_name, value in rule.declarations.items():

                current_specificity = applied_specificity.get(
                    property_name,
                    -1
                )

                if specificity >= current_specificity:

                    computed_style[
                        property_name
                    ] = value

                    applied_specificity[
                        property_name
                    ] = specificity


        # =========================
        # ESTILOS INLINE / JAVASCRIPT
        # =========================

        for property_name, value in element.style.items():

            computed_style[
                property_name
            ] = value


        return computed_style