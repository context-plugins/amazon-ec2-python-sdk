from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VpcLatticeExclusion(str, Enum):
    """Specifies whether to exclude VPC Lattice traffic from encryption enforcement."""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


VpcLatticeExclusionOrStr: TypeAlias = Annotated[VpcLatticeExclusion | str, open_enum_validator(VpcLatticeExclusion)]
