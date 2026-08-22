from dom import Element


class StyleDiscovery:

    def discover(self, dom):

        stylesheets = []

        self._search(dom, stylesheets)

        return stylesheets

    def _search(self, node, stylesheets):

        if isinstance(node, Element):

            if node.tag == "link":

                rel = node.attributes.get("rel")
                href = node.attributes.get("href")

                if rel == "stylesheet" and href:
                    stylesheets.append(href)

        for child in node.children:
            self._search(child, stylesheets)