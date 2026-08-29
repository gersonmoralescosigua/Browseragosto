class HTTPClient:

    def send(self, connection, request):

        print("[HTTP] Enviando petición...")

        request_bytes = request.encode("utf-8")

        connection.sendall(
            request_bytes
        )

        print("[HTTP] Petición enviada.")
        print("[HTTP] Recibiendo respuesta...")


        response = b""

        while True:

            chunk = connection.recv(4096)

            if not chunk:
                break

            response += chunk

            print(
                f"[HTTP] Fragmento recibido: {len(chunk)} bytes"
            )


        print(
            f"[HTTP] Total recibido: {len(response)} bytes"
        )

        return response