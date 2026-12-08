from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DiskImageFormatExportImageResult(str, Enum):
    """The disk image format for the exported image."""

    VMDK = "VMDK"
    RAW = "RAW"
    VHD = "VHD"

    __str__ = str.__str__


DiskImageFormatExportImageResultOrStr: TypeAlias = Annotated[
    DiskImageFormatExportImageResult | str, open_enum_validator(DiskImageFormatExportImageResult)
]
