from dify_plugin import Tool  # ty: ignore[import-not-found]
from ignav import Ignav  # ty: ignore[import-not-found]


class SearchFlights(Tool):
    def _invoke(self, tool_parameters):
        client = Ignav(self.runtime.credentials.get("api_key") or "")
        data = client.search(
            origin=tool_parameters["origin"],
            destination=tool_parameters["destination"],
            departure_date=tool_parameters["departure_date"],
            return_date=tool_parameters.get("return_date") or None,
        )
        data["itineraries"] = data["itineraries"][:5]
        yield self.create_json_message(data)
