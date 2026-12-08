from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VolumeType(str, Enum):
    """The volume type. For more information, see Amazon EBS volume types in the Amazon EBS User Guide."""

    STANDARD = "standard"
    IO1 = "io1"
    IO2 = "io2"
    GP2 = "gp2"
    SC1 = "sc1"
    ST1 = "st1"
    GP3 = "gp3"

    __str__ = str.__str__


VolumeTypeOrStr: TypeAlias = Annotated[VolumeType | str, open_enum_validator(VolumeType)]
