from abc import ABC, abstractmethod


class BaseNFTClient(ABC):

    @abstractmethod
    async def get_nft_data(self, model, background):
        pass