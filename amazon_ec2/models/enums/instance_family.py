from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstanceFamily(str, Enum):
    """The instance family."""

    T2 = "t2"
    T3 = "t3"
    T3A = "t3a"
    T4G = "t4g"
    T8I = "t8i"

    __str__ = str.__str__


InstanceFamilyOrStr: TypeAlias = Annotated[InstanceFamily | str, open_enum_validator(InstanceFamily)]
