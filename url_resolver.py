from urllib.parse import urljoin


class URLResolver:

    def resolve(self, base_url, resource):

        absolute_url = urljoin(
            base_url,
            resource
        )

        return absolute_url