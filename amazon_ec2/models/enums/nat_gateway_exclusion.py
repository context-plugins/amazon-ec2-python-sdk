from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NatGatewayExclusion(str, Enum):
    """Specifies whether to exclude NAT gateway traffic from encryption enforcement."""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


NatGatewayExclusionOrStr: TypeAlias = Annotated[NatGatewayExclusion | str, open_enum_validator(NatGatewayExclusion)]
