
from app.strategies.base_strategy import BaseSplitStrategy


class EqualSplitStrategy(BaseSplitStrategy):

    def calculate(self, total_amount_paise: int, data: dict):
        participant_ids = sorted(data["participant_ids"])

        if not participant_ids:
            raise ValueError("At least one participant is required")

        base_amount, remainder = divmod(
            total_amount_paise,
            len(participant_ids)
        )

        splits = []

        for index, user_id in enumerate(participant_ids):
            amount = base_amount

            if index < remainder:
                amount += 1

            splits.append({
                "user_id": user_id,
                "amount_paise": amount
            })

        return splits
