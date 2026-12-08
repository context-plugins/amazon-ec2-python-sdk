from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LastVersionCreationStatus(str, Enum):
    """The status for the last time a version was created. Each version is a snapshot of what CIDRs matched your rules
    at that moment in time. The version number increments every time the CIDR list changes due to infrastructure
    changes."""

    PENDING = "pending"
    SUCCESS = "success"
    FAILURE = "failure"

    __str__ = str.__str__


LastVersionCreationStatusOrStr: TypeAlias = Annotated[
    LastVersionCreationStatus | str, open_enum_validator(LastVersionCreationStatus)
]
