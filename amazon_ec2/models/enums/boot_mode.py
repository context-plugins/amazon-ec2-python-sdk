from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BootMode(str, Enum):
    """The boot mode of the image. For more information, see Instance launch behavior with Amazon EC2 boot modes in the
    Amazon EC2 User Guide."""

    LEGACY_BIOS = "legacy-bios"
    UEFI = "uefi"
    UEFI_PREFERRED = "uefi-preferred"

    __str__ = str.__str__


BootModeOrStr: TypeAlias = Annotated[BootMode | str, open_enum_validator(BootMode)]
