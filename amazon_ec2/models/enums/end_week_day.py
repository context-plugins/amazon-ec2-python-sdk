from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EndWeekDay(str, Enum):
    """The day on which the time range ends."""

    SUNDAY = "sunday"
    MONDAY = "monday"
    TUESDAY = "tuesday"
    WEDNESDAY = "wednesday"
    THURSDAY = "thursday"
    FRIDAY = "friday"
    SATURDAY = "saturday"

    __str__ = str.__str__


EndWeekDayOrStr: TypeAlias = Annotated[EndWeekDay | str, open_enum_validator(EndWeekDay)]
