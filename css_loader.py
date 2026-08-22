class CSSSource:

    def __init__(self, filename, source):
        self.filename = filename
        self.source = source


class CSSLoader:

    def load(self, path):

        with open(path, "r", encoding="utf-8") as file:
            source = file.read()

        return CSSSource(path, source)