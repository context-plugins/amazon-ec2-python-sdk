from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.auto_accept_shared_attachments import AutoAcceptSharedAttachmentsOrStr
from .enums.default_route_table_association import DefaultRouteTableAssociationOrStr
from .enums.default_route_table_propagation import DefaultRouteTablePropagationOrStr
from .enums.dns_support import DnsSupportOrStr
from .enums.multicast_support import MulticastSupportOrStr
from .enums.security_group_referencing_support import SecurityGroupReferencingSupportOrStr
from .enums.vpn_ecmp_support import VpnEcmpSupportOrStr


class TransitGatewayRequestOptions(SdkBaseModel):
    amazon_side_asn: Optional[int] = Field(default=UNSET, alias="AmazonSideAsn")
    """A private Autonomous System Number (ASN) for the Amazon side of a BGP session. The range is 64512 to 65534 for
    16-bit ASNs and 4200000000 to 4294967294 for 32-bit ASNs. The default is 64512."""

    auto_accept_shared_attachments: Optional[AutoAcceptSharedAttachmentsOrStr] = Field(
        default=UNSET, alias="AutoAcceptSharedAttachments"
    )
    """Enable or disable automatic acceptance of attachment requests. Disabled by default."""

    default_route_table_association: Optional[DefaultRouteTableAssociationOrStr] = Field(
        default=UNSET, alias="DefaultRouteTableAssociation"
    )
    """Enable or disable automatic association with the default association route table. Enabled by default."""

    default_route_table_propagation: Optional[DefaultRouteTablePropagationOrStr] = Field(
        default=UNSET, alias="DefaultRouteTablePropagation"
    )
    """Enable or disable automatic propagation of routes to the default propagation route table. Enabled by default."""

    vpn_ecmp_support: Optional[VpnEcmpSupportOrStr] = Field(default=UNSET, alias="VpnEcmpSupport")
    """Enable or disable Equal Cost Multipath Protocol support. Enabled by default."""

    dns_support: Optional[DnsSupportOrStr] = Field(default=UNSET, alias="DnsSupport")
    """Enable or disable DNS support. Enabled by default."""

    security_group_referencing_support: Optional[SecurityGroupReferencingSupportOrStr] = Field(
        default=UNSET, alias="SecurityGroupReferencingSupport"
    )
    """Enables you to reference a security group across VPCs attached to a transit gateway to simplify security group
    management. This option is disabled by default. For more information about security group referencing, see Security
    group referencing in the Amazon Web Services Transit Gateways Guide."""

    multicast_support: Optional[MulticastSupportOrStr] = Field(default=UNSET, alias="MulticastSupport")
    """Indicates whether multicast is enabled on the transit gateway"""

    transit_gateway_cidr_blocks: Optional[list[str]] = Field(default=UNSET, alias="TransitGatewayCidrBlocks")
    """One or more IPv4 or IPv6 CIDR blocks for the transit gateway. Must be a size /24 CIDR block or larger for IPv4,
    or a size /64 CIDR block or larger for IPv6."""


class TransitGatewayRequestOptionsDict(TypedDict):
    amazon_side_asn: NotRequired[int]
    auto_accept_shared_attachments: NotRequired[AutoAcceptSharedAttachmentsOrStr]
    default_route_table_association: NotRequired[DefaultRouteTableAssociationOrStr]
    default_route_table_propagation: NotRequired[DefaultRouteTablePropagationOrStr]
    vpn_ecmp_support: NotRequired[VpnEcmpSupportOrStr]
    dns_support: NotRequired[DnsSupportOrStr]
    security_group_referencing_support: NotRequired[SecurityGroupReferencingSupportOrStr]
    multicast_support: NotRequired[MulticastSupportOrStr]
    transit_gateway_cidr_blocks: NotRequired[list[str]]
