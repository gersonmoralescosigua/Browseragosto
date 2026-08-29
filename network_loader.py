from url_parser import URLParser
from dns_resolver import DNSResolver
from tcp_connection import TCPConnection
from tls_connection import TLSConnection
from http_request import HTTPRequestBuilder
from http_client import HTTPClient
from http_response_parser import HTTPResponseParser
from chunked_decoder import ChunkedDecoder


class NetworkLoader:

    def __init__(self, cafile=None):

        self.cafile = cafile


    def load(self, url):

        parsed = URLParser().parse(
            url
        )

        print(
            f"\n[NETWORK] Cargando: {url}"
        )


        # DNS

        ip_address = DNSResolver().resolve(
            parsed.host
        )


        # TCP

        tcp_socket = TCPConnection().connect(
            parsed.host,
            ip_address,
            parsed.port
        )


        # TLS

        tls_socket = TLSConnection().connect(
            tcp_socket,
            parsed.host,
            self.cafile
        )


        # HTTP REQUEST

        request = HTTPRequestBuilder().build(
            parsed.host,
            parsed.resource
        )


        # SEND / RECEIVE

        response_bytes = HTTPClient().send(
            tls_socket,
            request
        )


        tls_socket.close()


        # RESPONSE PARSER

        response = HTTPResponseParser().parse(
            response_bytes
        )


        # CHUNKED

        transfer_encoding = response.headers.get(
            "transfer-encoding",
            ""
        ).lower()

        if transfer_encoding == "chunked":

            response.body = ChunkedDecoder().decode(
                response.body
            )


        return response