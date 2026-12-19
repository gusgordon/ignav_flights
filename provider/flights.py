from dify_plugin import ToolProvider  # ty: ignore[import-not-found]
from dify_plugin.errors.tool import ToolProviderCredentialValidationError  # ty: ignore[import-not-found]
from ignav import Ignav  # ty: ignore[import-not-found]


class IgnavProvider(ToolProvider):
    def _validate_credentials(self, credentials):
        try:
            Ignav(credentials.get("api_key") or "").airports("SFO", limit=1)
        except (OSError, ValueError):
            raise ToolProviderCredentialValidationError(
                "Could not check the Ignav key. Check API access and try again."
            ) from None
