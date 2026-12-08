from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CodeDeleteQueuedReservedInstancesError(str, Enum):
    """The error code."""

    RESERVED_INSTANCES_ID_INVALID = "reserved-instances-id-invalid"
    RESERVED_INSTANCES_NOT_IN_QUEUED_STATE = "reserved-instances-not-in-queued-state"
    UNEXPECTED_ERROR = "unexpected-error"

    __str__ = str.__str__


CodeDeleteQueuedReservedInstancesErrorOrStr: TypeAlias = Annotated[
    CodeDeleteQueuedReservedInstancesError | str, open_enum_validator(CodeDeleteQueuedReservedInstancesError)
]
