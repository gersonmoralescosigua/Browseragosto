class HTTPStatusHandler:

    def handle(self, response):

        status = response.status
        reason = response.reason

        print(
            f"[HTTP] {status} {reason}"
        )


        if status == 200:

            print(
                "[HTTP] Recurso disponible."
            )

            return True


        elif status == 301:

            print(
                "[HTTP] Redirección permanente."
            )

            return False


        elif status == 302:

            print(
                "[HTTP] Redirección."
            )

            return False


        elif status == 404:

            print(
                "[HTTP] Recurso no encontrado."
            )

            print(
                "No fue posible cargar el recurso."
            )

            return False


        elif status == 500:

            print(
                "[HTTP] Error del servidor."
            )

            return False


        else:

            print(
                "[HTTP] Código de estado no manejado."
            )

            return False