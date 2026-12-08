from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BootModeVariantEnkyxs(str, Enum):
    """The boot mode of the AMI. A value of uefi-preferred indicates that the AMI supports both UEFI and Legacy BIOS.
    The operating system contained in the AMI must be configured to support the specified boot mode. For more
    information, see Instance launch behavior with Amazon EC2 boot modes in the Amazon EC2 User Guide."""

    LEGACY_BIOS = "legacy-bios"
    UEFI = "uefi"
    UEFI_PREFERRED = "uefi-preferred"

    __str__ = str.__str__


BootModeVariantEnkyxsOrStr: TypeAlias = Annotated[
    BootModeVariantEnkyxs | str, open_enum_validator(BootModeVariantEnkyxs)
]
