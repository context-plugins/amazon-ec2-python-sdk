from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CapacityManagerStatusEnableCapacityManagerResult(str, Enum):
    """The current status of Capacity Manager after the enable operation."""

    ENABLED = "enabled"
    DISABLED = "disabled"

    __str__ = str.__str__


CapacityManagerStatusEnableCapacityManagerResultOrStr: TypeAlias = Annotated[
    CapacityManagerStatusEnableCapacityManagerResult | str,
    open_enum_validator(CapacityManagerStatusEnableCapacityManagerResult),
]
