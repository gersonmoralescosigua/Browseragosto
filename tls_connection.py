import ssl


class TLSConnection:

    def connect(
        self,
        tcp_socket,
        host,
        cafile=None
    ):

        print("[TLS] Iniciando handshake...")

        # =========================
        # SERVIDOR LOCAL
        # =========================

        if cafile is not None:

            context = ssl.create_default_context(
                cafile=cafile
            )

        # =========================
        # SITIOS PUBLICOS
        # =========================

        else:

            context = ssl.SSLContext(
                ssl.PROTOCOL_TLS_CLIENT
            )

            context.verify_mode = ssl.CERT_REQUIRED

            context.check_hostname = True


            # Cargar certificados confiables
            # del almacen ROOT de Windows

            certificates = ssl.enum_certificates(
                "ROOT"
            )

            loaded = 0

            for cert_bytes, encoding, trust in certificates:

                if encoding != "x509_asn":
                    continue

                try:

                    pem = ssl.DER_cert_to_PEM_cert(
                        cert_bytes
                    )

                    context.load_verify_locations(
                        cadata=pem
                    )

                    loaded += 1

                except ssl.SSLError:
                    continue


            print(
                "[TLS] Certificados ROOT cargados:",
                loaded
            )


        # =========================
        # TLS HANDSHAKE
        # =========================

        tls_socket = context.wrap_socket(
            tcp_socket,
            server_hostname=host
        )


        print(
            "[TLS] Conexión segura establecida."
        )

        print(
            "[TLS] Versión:",
            tls_socket.version()
        )

        print(
            "[TLS] Cipher:",
            tls_socket.cipher()
        )


        certificate = tls_socket.getpeercert()

        if certificate:

            print(
                "[TLS] Certificado validado."
            )


        return tls_socket