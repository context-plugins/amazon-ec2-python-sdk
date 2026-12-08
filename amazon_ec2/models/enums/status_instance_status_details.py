from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusInstanceStatusDetails(str, Enum):
    """The status."""

    PASSED = "passed"
    FAILED = "failed"
    INSUFFICIENT_DATA = "insufficient-data"
    INITIALIZING = "initializing"

    __str__ = str.__str__


StatusInstanceStatusDetailsOrStr: TypeAlias = Annotated[
    StatusInstanceStatusDetails | str, open_enum_validator(StatusInstanceStatusDetails)
]
