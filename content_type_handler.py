class ContentTypeHandler:

    def get_type(self, response):

        content_type = response.headers.get(
            "content-type",
            ""
        )

        media_type = content_type.split(
            ";",
            1
        )[0].strip().lower()

        return media_type


    def get_destination(self, response):

        media_type = self.get_type(
            response
        )

        if media_type == "text/html":
            return "HTML Parser -> DOM"

        if media_type == "text/css":
            return "CSS Parser -> CSSOM"

        if media_type in (
            "application/javascript",
            "text/javascript"
        ):
            return "QuickJS"

        return "Tipo de contenido no soportado"