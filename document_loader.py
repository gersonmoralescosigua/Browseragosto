class DocumentLoader:

    def load(self, ruta):
        with open(ruta, "r", encoding="utf-8") as archivo:
            return archivo.read()