from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateImageMetadata(str, Enum):
    """The current state of the AMI. If the state is available, the AMI is successfully registered and can be used to
    launch an instance."""

    PENDING = "pending"
    AVAILABLE = "available"
    INVALID = "invalid"
    DEREGISTERED = "deregistered"
    TRANSIENT = "transient"
    FAILED = "failed"
    ERROR = "error"
    DISABLED = "disabled"

    __str__ = str.__str__


StateImageMetadataOrStr: TypeAlias = Annotated[StateImageMetadata | str, open_enum_validator(StateImageMetadata)]
