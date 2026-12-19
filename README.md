# Ignav Flights

Install the plugin in Dify and add the tools to your agent. Supply a key from the [Ignav dashboard](https://ignav.com/dashboard) in the provider credential field. The plugin connects only to ignav.com over HTTPS and needs outbound access to that host. Validation uses one metered airport lookup. Searches and booking lookups are separate [requests](https://ignav.com/pricing).

Try “Find one-way flights for one adult from SFO to JFK 30 days from today.” Search returns up to five itineraries in the US market, or an empty list. Choose a result with an `ignav_id` and ask for its checkout options. If links expire, repeat the search. The plugin returns seller links so you can check prices and the itinerary. It cannot make a reservation or take payment. For a split trip, verify both purchases before paying.

[API docs](https://ignav.com/docs/search) · [Source](https://github.com/gusgordon/ignav_flights) · [Privacy](PRIVACY.md) · [Support](mailto:gus@ignav.com)
