from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatisticVariantJxrggu(str, Enum):
    """The statistic used for the disabled subscription."""

    P50 = "p50"

    __str__ = str.__str__


StatisticVariantJxrgguOrStr: TypeAlias = Annotated[
    StatisticVariantJxrggu | str, open_enum_validator(StatisticVariantJxrggu)
]
