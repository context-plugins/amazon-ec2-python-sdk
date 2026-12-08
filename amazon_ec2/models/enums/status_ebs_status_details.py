from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusEbsStatusDetails(str, Enum):
    """The result of the attached EBS status check."""

    PASSED = "passed"
    FAILED = "failed"
    INSUFFICIENT_DATA = "insufficient-data"
    INITIALIZING = "initializing"

    __str__ = str.__str__


StatusEbsStatusDetailsOrStr: TypeAlias = Annotated[
    StatusEbsStatusDetails | str, open_enum_validator(StatusEbsStatusDetails)
]
