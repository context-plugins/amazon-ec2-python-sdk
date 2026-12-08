from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SupportedBootMode(str, Enum):
    LEGACY_BIOS = "legacy-bios"
    UEFI = "uefi"

    __str__ = str.__str__


SupportedBootModeOrStr: TypeAlias = Annotated[SupportedBootMode | str, open_enum_validator(SupportedBootMode)]
