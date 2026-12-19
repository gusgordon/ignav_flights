# Ignav Flights privacy

Dify manages the API key. The plugin sends it in an HTTPS header to ignav.com for an airport lookup when validating credentials and for each requested tool call. Search sends airport or city codes and travel dates. A booking lookup sends the selected itinerary ID. Results including seller links go back to Dify and may appear in app history or model context. Keep keys and passenger details out of prompts.

The plugin maintains no separate storage or logs and contacts no other services. Your Dify deployment controls its own data retention. [Ignav's privacy policy](https://ignav.com/privacy) describes usage logs, service providers and deletion requests. Contact gus@ignav.com for Ignav data requests.
