from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Igmpv2SupportTransitGatewayMulticastDomainOptions(str, Enum):
    """Indicates whether Internet Group Management Protocol (IGMP) version 2 is turned on for the transit gateway
    multicast domain."""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


Igmpv2SupportTransitGatewayMulticastDomainOptionsOrStr: TypeAlias = Annotated[
    Igmpv2SupportTransitGatewayMulticastDomainOptions | str,
    open_enum_validator(Igmpv2SupportTransitGatewayMulticastDomainOptions),
]
