class ChunkedDecoder:

    def decode(self, body):

        result = b""

        position = 0

        while True:

            # Buscar el final de la línea
            # que contiene el tamaño del chunk

            line_end = body.find(
                b"\r\n",
                position
            )

            if line_end == -1:
                raise ValueError(
                    "Chunk inválido: tamaño no encontrado"
                )


            # Tamaño hexadecimal

            size_line = body[
                position:line_end
            ]

            # Por si existen extensiones:
            # 1A;extension=algo

            size_text = size_line.split(
                b";",
                1
            )[0]

            chunk_size = int(
                size_text,
                16
            )


            # Chunk final

            if chunk_size == 0:
                break


            # Inicio de los datos

            chunk_start = (
                line_end + 2
            )

            chunk_end = (
                chunk_start +
                chunk_size
            )


            # Agregar contenido real

            result += body[
                chunk_start:chunk_end
            ]


            # Saltar:
            # datos + \r\n

            position = (
                chunk_end + 2
            )


        return result