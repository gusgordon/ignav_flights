from urllib.error import HTTPError

from dify_plugin import Tool  # ty: ignore[import-not-found]
from ignav import Ignav  # ty: ignore[import-not-found]


class BookingLinks(Tool):
    def _invoke(self, tool_parameters):
        client = Ignav(self.runtime.credentials.get("api_key") or "")
        try:
            data = client.booking_links(ignav_id=tool_parameters["ignav_id"])
        except HTTPError as error:
            if error.code != 404:
                raise
            yield self.create_text_message("No links available. Search again for fresh fares.")
            return
        yield self.create_json_message(data)
