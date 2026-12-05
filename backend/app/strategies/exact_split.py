
from app.strategies.base_strategy import BaseSplitStrategy


class ExactSplitStrategy(BaseSplitStrategy):

    def calculate(self, total_amount_paise: int, data: dict):
        allocations = data["allocations"]

        total_split = sum(
            item.amount_paise for item in allocations
        )

        if total_split != total_amount_paise:
            raise ValueError(
                "The sum of individual shares must equal the expense amount"
            )

        return [
            {
                "user_id": item.user_id,
                "amount_paise": item.amount_paise
            }
            for item in allocations
        ]
