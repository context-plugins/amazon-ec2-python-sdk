from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VpcPeering(str, Enum):
    """The exclusion configuration for VPC peering connection resource."""

    ENABLING = "enabling"
    ENABLED = "enabled"
    DISABLING = "disabling"
    DISABLED = "disabled"

    __str__ = str.__str__


VpcPeeringOrStr: TypeAlias = Annotated[VpcPeering | str, open_enum_validator(VpcPeering)]
