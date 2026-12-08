from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BootModeVariantKqcoio(str, Enum):
    """The boot mode of the virtual machine. The uefi-preferred boot mode isn't supported for importing images. For more
    information, see Boot modes in the VM Import/Export User Guide."""

    LEGACY_BIOS = "legacy-bios"
    UEFI = "uefi"
    UEFI_PREFERRED = "uefi-preferred"

    __str__ = str.__str__


BootModeVariantKqcoioOrStr: TypeAlias = Annotated[
    BootModeVariantKqcoio | str, open_enum_validator(BootModeVariantKqcoio)
]
