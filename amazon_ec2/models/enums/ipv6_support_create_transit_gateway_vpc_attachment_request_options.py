from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Ipv6SupportCreateTransitGatewayVpcAttachmentRequestOptions(str, Enum):
    """Specifies whether IPv6 support is enabled for the attachment. When enabled, the transit gateway network interface
    receives an IPv6 address. When you enable route propagation, IPv6 VPC CIDRs propagate to the transit gateway route
    tables. When disabled, the network interface does not receive an IPv6 address, and IPv6 routes do not propagate. The
    setting does not filter IPv6 traffic. The default is disable."""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


Ipv6SupportCreateTransitGatewayVpcAttachmentRequestOptionsOrStr: TypeAlias = Annotated[
    Ipv6SupportCreateTransitGatewayVpcAttachmentRequestOptions | str,
    open_enum_validator(Ipv6SupportCreateTransitGatewayVpcAttachmentRequestOptions),
]
