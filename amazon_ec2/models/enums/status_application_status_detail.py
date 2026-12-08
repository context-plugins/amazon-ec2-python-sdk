from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusApplicationStatusDetail(str, Enum):
    """The status of the individual application status check. Possible values: passed – The check reached its success
    threshold. failed – The check reached its failure threshold. initializing – The check is initializing or has not
    reached a success or failure threshold. insufficient-data – The check does not have enough data to determine a
    result. not-applicable – The check does not apply to the instance. This value reflects the check result and is not
    affected by aggregation or suppression."""

    PASSED = "passed"
    FAILED = "failed"
    INITIALIZING = "initializing"
    INSUFFICIENT_DATA = "insufficient-data"
    NOT_APPLICABLE = "not-applicable"

    __str__ = str.__str__


StatusApplicationStatusDetailOrStr: TypeAlias = Annotated[
    StatusApplicationStatusDetail | str, open_enum_validator(StatusApplicationStatusDetail)
]
