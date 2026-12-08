from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ServiceState(str, Enum):
    """The service state."""

    PENDING = "Pending"
    AVAILABLE = "Available"
    DELETING = "Deleting"
    DELETED = "Deleted"
    FAILED = "Failed"

    __str__ = str.__str__


ServiceStateOrStr: TypeAlias = Annotated[ServiceState | str, open_enum_validator(ServiceState)]
