from dom import Element


class ScriptDiscovery:

    def discover(self, dom):

        scripts = []

        self._search(
            dom,
            scripts
        )

        return scripts


    def _search(self, node, scripts):

        if isinstance(node, Element):

            if node.tag == "script":

                src = node.attributes.get(
                    "src"
                )

                if src:
                    scripts.append(src)


        for child in node.children:

            self._search(
                child,
                scripts
            )