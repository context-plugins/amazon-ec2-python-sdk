from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Period(str, Enum):
    """The data aggregation time for the subscription."""

    FIVE_MINUTES = "five-minutes"
    FIFTEEN_MINUTES = "fifteen-minutes"
    ONE_HOUR = "one-hour"
    THREE_HOURS = "three-hours"
    ONE_DAY = "one-day"
    ONE_WEEK = "one-week"

    __str__ = str.__str__


PeriodOrStr: TypeAlias = Annotated[Period | str, open_enum_validator(Period)]
