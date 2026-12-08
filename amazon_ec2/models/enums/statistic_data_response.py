from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatisticDataResponse(str, Enum):
    """The statistic used for the network performance request."""

    P50 = "p50"

    __str__ = str.__str__


StatisticDataResponseOrStr: TypeAlias = Annotated[
    StatisticDataResponse | str, open_enum_validator(StatisticDataResponse)
]
