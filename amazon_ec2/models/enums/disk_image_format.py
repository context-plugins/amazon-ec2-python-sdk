from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DiskImageFormat(str, Enum):
    """The disk image format."""

    VMDK = "VMDK"
    RAW = "RAW"
    VHD = "VHD"

    __str__ = str.__str__


DiskImageFormatOrStr: TypeAlias = Annotated[DiskImageFormat | str, open_enum_validator(DiskImageFormat)]
