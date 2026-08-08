import re


class HTMLTokenizer:

    def tokenize(self, html):

        tokens = []

        partes = re.findall(r'<[^>]+>|[^<]+', html)

        for parte in partes:

            parte = parte.strip()

            if not parte:
                continue

            if parte.startswith("</"):

                etiqueta = parte[2:-1].strip()

                tokens.append(f"CLOSE_TAG({etiqueta})")

            elif parte.startswith("<"):

                etiqueta = parte[1:-1].strip()

                tokens.append(f"OPEN_TAG({etiqueta})")

            else:

                tokens.append(f"TEXT({parte})")

        return tokens