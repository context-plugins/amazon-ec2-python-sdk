from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VirtualPrivateGatewayExclusion(str, Enum):
    """Specifies whether to exclude virtual private gateway traffic from encryption enforcement."""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


VirtualPrivateGatewayExclusionOrStr: TypeAlias = Annotated[
    VirtualPrivateGatewayExclusion | str, open_enum_validator(VirtualPrivateGatewayExclusion)
]
