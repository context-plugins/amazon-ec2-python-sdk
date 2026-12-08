from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StaticSourcesSupportTransitGatewayMulticastDomainOptions(str, Enum):
    """Indicates whether support for statically configuring transit gateway multicast group sources is turned on."""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


StaticSourcesSupportTransitGatewayMulticastDomainOptionsOrStr: TypeAlias = Annotated[
    StaticSourcesSupportTransitGatewayMulticastDomainOptions | str,
    open_enum_validator(StaticSourcesSupportTransitGatewayMulticastDomainOptions),
]
