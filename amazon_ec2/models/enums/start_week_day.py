from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StartWeekDay(str, Enum):
    """The day on which the time range begins."""

    SUNDAY = "sunday"
    MONDAY = "monday"
    TUESDAY = "tuesday"
    WEDNESDAY = "wednesday"
    THURSDAY = "thursday"
    FRIDAY = "friday"
    SATURDAY = "saturday"

    __str__ = str.__str__


StartWeekDayOrStr: TypeAlias = Annotated[StartWeekDay | str, open_enum_validator(StartWeekDay)]
