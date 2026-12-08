from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NestedVirtualizationLaunchTemplateCpuOptions(str, Enum):
    """Indicates whether the instance is enabled for nested virtualization."""

    ENABLED = "enabled"
    DISABLED = "disabled"

    __str__ = str.__str__


NestedVirtualizationLaunchTemplateCpuOptionsOrStr: TypeAlias = Annotated[
    NestedVirtualizationLaunchTemplateCpuOptions | str,
    open_enum_validator(NestedVirtualizationLaunchTemplateCpuOptions),
]
