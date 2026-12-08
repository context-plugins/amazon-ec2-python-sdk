from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VpcPeeringExclusion(str, Enum):
    """Specifies whether to exclude VPC peering connection traffic from encryption enforcement."""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


VpcPeeringExclusionOrStr: TypeAlias = Annotated[VpcPeeringExclusion | str, open_enum_validator(VpcPeeringExclusion)]
