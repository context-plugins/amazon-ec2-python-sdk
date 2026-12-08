from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CurrentInstanceBootMode(str, Enum):
    """The boot mode that is used to boot the instance at launch or start. For more information, see Boot modes in the
    Amazon EC2 User Guide."""

    LEGACY_BIOS = "legacy-bios"
    UEFI = "uefi"

    __str__ = str.__str__


CurrentInstanceBootModeOrStr: TypeAlias = Annotated[
    CurrentInstanceBootMode | str, open_enum_validator(CurrentInstanceBootMode)
]
