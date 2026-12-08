from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VpcLattice(str, Enum):
    """The exclusion configuration for VPC Lattice service."""

    ENABLING = "enabling"
    ENABLED = "enabled"
    DISABLING = "disabling"
    DISABLED = "disabled"

    __str__ = str.__str__


VpcLatticeOrStr: TypeAlias = Annotated[VpcLattice | str, open_enum_validator(VpcLattice)]
