from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NestedVirtualizationCpuOptionsRequest(str, Enum):
    """Indicates whether to enable the instance for nested virtualization. Nested virtualization is supported only on
    8th generation Intel-based instance types (c8i, m8i, r8i, and their flex variants). When nested virtualization is
    enabled, Virtual Secure Mode (VSM) is automatically disabled for the instance."""

    ENABLED = "enabled"
    DISABLED = "disabled"

    __str__ = str.__str__


NestedVirtualizationCpuOptionsRequestOrStr: TypeAlias = Annotated[
    NestedVirtualizationCpuOptionsRequest | str, open_enum_validator(NestedVirtualizationCpuOptionsRequest)
]
