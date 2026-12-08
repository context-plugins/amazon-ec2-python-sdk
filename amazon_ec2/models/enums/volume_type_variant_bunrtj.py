from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VolumeTypeVariantBunrtj(str, Enum):
    """The volume type for the volume copy. If not specified, the volume type defaults to gp2."""

    STANDARD = "standard"
    IO1 = "io1"
    IO2 = "io2"
    GP2 = "gp2"
    SC1 = "sc1"
    ST1 = "st1"
    GP3 = "gp3"

    __str__ = str.__str__


VolumeTypeVariantBunrtjOrStr: TypeAlias = Annotated[
    VolumeTypeVariantBunrtj | str, open_enum_validator(VolumeTypeVariantBunrtj)
]
