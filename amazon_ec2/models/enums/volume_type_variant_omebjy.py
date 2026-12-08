from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VolumeTypeVariantOmebjy(str, Enum):
    """The target EBS volume type of the volume. For more information, see Amazon EBS volume types in the Amazon EBS
    User Guide. Default: The existing type is retained."""

    STANDARD = "standard"
    IO1 = "io1"
    IO2 = "io2"
    GP2 = "gp2"
    SC1 = "sc1"
    ST1 = "st1"
    GP3 = "gp3"

    __str__ = str.__str__


VolumeTypeVariantOmebjyOrStr: TypeAlias = Annotated[
    VolumeTypeVariantOmebjy | str, open_enum_validator(VolumeTypeVariantOmebjy)
]
