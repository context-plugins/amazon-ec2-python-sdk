from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SupportedRootDeviceType(str, Enum):
    EBS = "ebs"
    INSTANCE_STORE = "instance-store"

    __str__ = str.__str__


SupportedRootDeviceTypeOrStr: TypeAlias = Annotated[
    SupportedRootDeviceType | str, open_enum_validator(SupportedRootDeviceType)
]
