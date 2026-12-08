from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AutoAcceptSharedAssociationsTransitGatewayMulticastDomainOptions(str, Enum):
    """Indicates whether to automatically cross-account subnet associations that are associated with the transit gateway
    multicast domain."""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


AutoAcceptSharedAssociationsTransitGatewayMulticastDomainOptionsOrStr: TypeAlias = Annotated[
    AutoAcceptSharedAssociationsTransitGatewayMulticastDomainOptions | str,
    open_enum_validator(AutoAcceptSharedAssociationsTransitGatewayMulticastDomainOptions),
]
