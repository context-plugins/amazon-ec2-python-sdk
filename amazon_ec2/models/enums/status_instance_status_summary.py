from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusInstanceStatusSummary(str, Enum):
    """The status."""

    OK = "ok"
    IMPAIRED = "impaired"
    INSUFFICIENT_DATA = "insufficient-data"
    NOT_APPLICABLE = "not-applicable"
    INITIALIZING = "initializing"

    __str__ = str.__str__


StatusInstanceStatusSummaryOrStr: TypeAlias = Annotated[
    StatusInstanceStatusSummary | str, open_enum_validator(StatusInstanceStatusSummary)
]
