from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ContainerFormat(str, Enum):
    """The container format used to combine disk images with metadata (such as OVF). If absent, only the disk image is
    exported."""

    OVA = "ova"

    __str__ = str.__str__


ContainerFormatOrStr: TypeAlias = Annotated[ContainerFormat | str, open_enum_validator(ContainerFormat)]
