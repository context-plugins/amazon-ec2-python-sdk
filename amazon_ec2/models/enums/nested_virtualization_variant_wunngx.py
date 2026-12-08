from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NestedVirtualizationVariantWunngx(str, Enum):
    """Indicates whether to enable or disable nested virtualization for the instance. When nested virtualization is
    enabled, Virtual Secure Mode (VSM) is automatically disabled for the instance."""

    ENABLED = "enabled"
    DISABLED = "disabled"

    __str__ = str.__str__


NestedVirtualizationVariantWunngxOrStr: TypeAlias = Annotated[
    NestedVirtualizationVariantWunngx | str, open_enum_validator(NestedVirtualizationVariantWunngx)
]
