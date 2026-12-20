from app.config import settings
from app.integrations.mock_provider import MockProvider
from app.integrations.next_toppers import NextToppersProvider

def get_provider():
    if settings.integration_enabled:
        if not settings.next_toppers_api_base_url or not settings.next_toppers_api_token:
            raise RuntimeError("Integration enabled but official API configuration is missing")
        return NextToppersProvider(settings.next_toppers_api_base_url, settings.next_toppers_api_token)
    return MockProvider()
