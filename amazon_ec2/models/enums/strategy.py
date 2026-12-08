from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Strategy(str, Enum):
    """The placement strategy."""

    CLUSTER = "cluster"
    SPREAD = "spread"
    PARTITION = "partition"
    PRECISION_TIME = "precision-time"

    __str__ = str.__str__


StrategyOrStr: TypeAlias = Annotated[Strategy | str, open_enum_validator(Strategy)]
