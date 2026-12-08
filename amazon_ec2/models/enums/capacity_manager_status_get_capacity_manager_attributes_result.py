from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CapacityManagerStatusGetCapacityManagerAttributesResult(str, Enum):
    """The current status of Capacity Manager."""

    ENABLED = "enabled"
    DISABLED = "disabled"

    __str__ = str.__str__


CapacityManagerStatusGetCapacityManagerAttributesResultOrStr: TypeAlias = Annotated[
    CapacityManagerStatusGetCapacityManagerAttributesResult | str,
    open_enum_validator(CapacityManagerStatusGetCapacityManagerAttributesResult),
]
