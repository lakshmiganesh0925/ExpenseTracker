
from abc import ABC, abstractmethod


class BaseSplitStrategy(ABC):

    @abstractmethod
    def calculate(self, total_amount_paise: int, data: dict) -> list[dict]:
        pass
