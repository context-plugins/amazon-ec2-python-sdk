from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NestedVirtualizationModifyInstanceCpuOptionsResult(str, Enum):
    """Indicates whether nested virtualization has been enabled or disabled."""

    ENABLED = "enabled"
    DISABLED = "disabled"

    __str__ = str.__str__


NestedVirtualizationModifyInstanceCpuOptionsResultOrStr: TypeAlias = Annotated[
    NestedVirtualizationModifyInstanceCpuOptionsResult | str,
    open_enum_validator(NestedVirtualizationModifyInstanceCpuOptionsResult),
]
