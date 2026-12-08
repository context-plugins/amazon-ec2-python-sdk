from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PeriodDataResponse(str, Enum):
    """The period used for the network performance request."""

    FIVE_MINUTES = "five-minutes"
    FIFTEEN_MINUTES = "fifteen-minutes"
    ONE_HOUR = "one-hour"
    THREE_HOURS = "three-hours"
    ONE_DAY = "one-day"
    ONE_WEEK = "one-week"

    __str__ = str.__str__


PeriodDataResponseOrStr: TypeAlias = Annotated[PeriodDataResponse | str, open_enum_validator(PeriodDataResponse)]
