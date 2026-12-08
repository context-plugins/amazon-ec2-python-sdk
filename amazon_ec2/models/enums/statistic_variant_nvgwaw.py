from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatisticVariantNvgwaw(str, Enum):
    """The statistic used for the enabled subscription."""

    P50 = "p50"

    __str__ = str.__str__


StatisticVariantNvgwawOrStr: TypeAlias = Annotated[
    StatisticVariantNvgwaw | str, open_enum_validator(StatisticVariantNvgwaw)
]
