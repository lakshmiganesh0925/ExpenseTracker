
from app.strategies.equal_split import EqualSplitStrategy
from app.strategies.exact_split import ExactSplitStrategy
from app.strategies.percentage_split import PercentageSplitStrategy


def get_split_strategy(split_type: str):

    strategies = {
        "equal": EqualSplitStrategy(),
        "exact": ExactSplitStrategy(),
        "percentage": PercentageSplitStrategy()
    }

    strategy = strategies.get(split_type)

    if not strategy:
        raise ValueError("Unsupported split type")

    return strategy
