class JavaScriptSource:

    def __init__(self, filename, source):
        self.filename = filename
        self.source = source


class ScriptLoader:

    def load(self, path):

        with open(path, "r", encoding="utf-8") as file:
            source = file.read()

        return JavaScriptSource(path, source)