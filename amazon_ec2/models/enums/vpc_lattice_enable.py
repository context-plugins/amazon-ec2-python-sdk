from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VpcLatticeEnable(str, Enum):
    """Specifies whether to exclude VPC Lattice service from account-level encryption enforcement."""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


VpcLatticeEnableOrStr: TypeAlias = Annotated[VpcLatticeEnable | str, open_enum_validator(VpcLatticeEnable)]
