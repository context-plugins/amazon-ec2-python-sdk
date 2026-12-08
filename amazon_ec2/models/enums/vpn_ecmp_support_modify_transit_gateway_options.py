from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VpnEcmpSupportModifyTransitGatewayOptions(str, Enum):
    """Enable or disable Equal Cost Multipath Protocol support."""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


VpnEcmpSupportModifyTransitGatewayOptionsOrStr: TypeAlias = Annotated[
    VpnEcmpSupportModifyTransitGatewayOptions | str, open_enum_validator(VpnEcmpSupportModifyTransitGatewayOptions)
]
