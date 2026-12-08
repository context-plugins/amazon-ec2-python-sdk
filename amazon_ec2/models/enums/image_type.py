from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ImageType(str, Enum):
    """The type of image."""

    MACHINE = "machine"
    KERNEL = "kernel"
    RAMDISK = "ramdisk"

    __str__ = str.__str__


ImageTypeOrStr: TypeAlias = Annotated[ImageType | str, open_enum_validator(ImageType)]
