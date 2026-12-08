from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VpnEcmpSupportTransitGatewayOptions(str, Enum):
    """Indicates whether Equal Cost Multipath Protocol support is enabled."""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


VpnEcmpSupportTransitGatewayOptionsOrStr: TypeAlias = Annotated[
    VpnEcmpSupportTransitGatewayOptions | str, open_enum_validator(VpnEcmpSupportTransitGatewayOptions)
]
