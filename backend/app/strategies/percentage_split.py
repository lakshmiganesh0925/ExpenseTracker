
from decimal import Decimal, ROUND_FLOOR

from app.strategies.base_strategy import BaseSplitStrategy


class PercentageSplitStrategy(BaseSplitStrategy):

    def calculate(self, total_amount_paise: int, data: dict):
        allocations = data["allocations"]

        total_percentage = sum(
            (item.percentage for item in allocations),
            Decimal("0")
        )

        if total_percentage != Decimal("100"):
            raise ValueError(
                "The sum of percentages must equal 100"
            )

        calculated = []

        for item in allocations:
            raw_amount = (
                Decimal(total_amount_paise)
                * item.percentage
                / Decimal("100")
            )

            whole_paise = int(
                raw_amount.to_integral_value(rounding=ROUND_FLOOR)
            )

            fractional_paise = raw_amount - Decimal(whole_paise)

            calculated.append({
                "user_id": item.user_id,
                "amount_paise": whole_paise,
                "remainder": fractional_paise
            })

        remaining = total_amount_paise - sum(
            item["amount_paise"] for item in calculated
        )

        # Give remaining paise to the largest fractional remainders.
        calculated.sort(
            key=lambda item: (-item["remainder"], item["user_id"])
        )

        for index in range(remaining):
            calculated[index]["amount_paise"] += 1

        return [
            {
                "user_id": item["user_id"],
                "amount_paise": item["amount_paise"]
            }
            for item in sorted(
                calculated,
                key=lambda item: item["user_id"]
            )
        ]
