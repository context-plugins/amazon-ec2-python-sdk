from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CapacityManagerStatus(str, Enum):
    """The current status of Capacity Manager after the disable operation."""

    ENABLED = "enabled"
    DISABLED = "disabled"

    __str__ = str.__str__


CapacityManagerStatusOrStr: TypeAlias = Annotated[
    CapacityManagerStatus | str, open_enum_validator(CapacityManagerStatus)
]
