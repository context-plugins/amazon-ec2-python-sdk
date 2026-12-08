from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateVpcEncryptionControl(str, Enum):
    """The current state of the VPC Encryption Control configuration."""

    ENFORCE_IN_PROGRESS = "enforce-in-progress"
    MONITOR_IN_PROGRESS = "monitor-in-progress"
    ENFORCE_FAILED = "enforce-failed"
    MONITOR_FAILED = "monitor-failed"
    DELETING = "deleting"
    DELETED = "deleted"
    AVAILABLE = "available"
    CREATING = "creating"
    DELETE_FAILED = "delete-failed"

    __str__ = str.__str__


StateVpcEncryptionControlOrStr: TypeAlias = Annotated[
    StateVpcEncryptionControl | str, open_enum_validator(StateVpcEncryptionControl)
]
