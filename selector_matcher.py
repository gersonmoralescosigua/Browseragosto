class SelectorMatcher:

    def matches(self, element, selector):

        # Selector por ID
        if selector.startswith("#"):

            element_id = element.attributes.get("id")

            return element_id == selector[1:]


        # Selector por clase
        if selector.startswith("."):

            element_classes = element.attributes.get(
                "class",
                ""
            ).split()

            return selector[1:] in element_classes


        # Selector por etiqueta
        return element.tag == selector