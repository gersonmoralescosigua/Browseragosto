from http_response import HTTPResponse


class HTTPResponseParser:

    def parse(self, response_bytes):

        header_bytes, body = response_bytes.split(
            b"\r\n\r\n",
            1
        )

        header_text = header_bytes.decode(
            "iso-8859-1"
        )

        lines = header_text.split("\r\n")


        # =========================
        # STATUS LINE
        # =========================

        status_line = lines[0]

        parts = status_line.split(
            " ",
            2
        )

        version = parts[0]

        status = int(
            parts[1]
        )

        reason = ""

        if len(parts) > 2:
            reason = parts[2]


        # =========================
        # HEADERS
        # =========================

        headers = {}

        for line in lines[1:]:

            if ":" not in line:
                continue

            name, value = line.split(
                ":",
                1
            )

            headers[
                name.strip().lower()
            ] = value.strip()


        return HTTPResponse(
            version,
            status,
            reason,
            headers,
            body
        )