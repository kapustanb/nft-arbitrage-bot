from app.services.clients.base import BaseNFTClient
from app.services.clients.http_client import HTTPClient
from app.config import MOCK_API_URL

class PortalsClient(BaseNFTClient):

    def __init__(self, api_data=None):
        self.api_data = api_data
        self.http_client = HTTPClient()

    async def get_nft_data(self, model, background):

        data = await self.http_client.get(
            MOCK_API_URL,
            params={
                "model": model,
                "background": background,
                "marketplace": "portals"
            }
        )

        if data is None:
            return None

        return {
            "floor_price": data["floor_price"],
            "sales_7d": data["sales_7d"]
        }