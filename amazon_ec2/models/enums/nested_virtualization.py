from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NestedVirtualization(str, Enum):
    """Indicates whether the instance is enabled for nested virtualization."""

    ENABLED = "enabled"
    DISABLED = "disabled"

    __str__ = str.__str__


NestedVirtualizationOrStr: TypeAlias = Annotated[NestedVirtualization | str, open_enum_validator(NestedVirtualization)]
