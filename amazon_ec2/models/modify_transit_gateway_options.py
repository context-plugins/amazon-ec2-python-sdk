from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.auto_accept_shared_attachments_modify_transit_gateway_options import (
    AutoAcceptSharedAttachmentsModifyTransitGatewayOptionsOrStr,
)
from .enums.default_route_table_association_modify_transit_gateway_options import (
    DefaultRouteTableAssociationModifyTransitGatewayOptionsOrStr,
)
from .enums.default_route_table_propagation_modify_transit_gateway_options import (
    DefaultRouteTablePropagationModifyTransitGatewayOptionsOrStr,
)
from .enums.dns_support_modify_transit_gateway_options import DnsSupportModifyTransitGatewayOptionsOrStr
from .enums.encryption_support_modify_transit_gateway_options import EncryptionSupportModifyTransitGatewayOptionsOrStr
from .enums.security_group_referencing_support import SecurityGroupReferencingSupportOrStr
from .enums.vpn_ecmp_support_modify_transit_gateway_options import VpnEcmpSupportModifyTransitGatewayOptionsOrStr


class ModifyTransitGatewayOptions(SdkBaseModel):
    add_transit_gateway_cidr_blocks: Optional[list[str]] = Field(default=UNSET, alias="AddTransitGatewayCidrBlocks")
    """Adds IPv4 or IPv6 CIDR blocks for the transit gateway. Must be a size /24 CIDR block or larger for IPv4, or a
    size /64 CIDR block or larger for IPv6."""

    remove_transit_gateway_cidr_blocks: Optional[list[str]] = Field(
        default=UNSET, alias="RemoveTransitGatewayCidrBlocks"
    )
    """Removes CIDR blocks for the transit gateway."""

    vpn_ecmp_support: Optional[VpnEcmpSupportModifyTransitGatewayOptionsOrStr] = Field(
        default=UNSET, alias="VpnEcmpSupport"
    )
    """Enable or disable Equal Cost Multipath Protocol support."""

    dns_support: Optional[DnsSupportModifyTransitGatewayOptionsOrStr] = Field(default=UNSET, alias="DnsSupport")
    """Enable or disable DNS support."""

    security_group_referencing_support: Optional[SecurityGroupReferencingSupportOrStr] = Field(
        default=UNSET, alias="SecurityGroupReferencingSupport"
    )
    """Enables you to reference a security group across VPCs attached to a transit gateway to simplify security group
    management. This option is disabled by default. For more information about security group referencing, see Security
    group referencing in the Amazon Web Services Transit Gateways Guide."""

    auto_accept_shared_attachments: Optional[AutoAcceptSharedAttachmentsModifyTransitGatewayOptionsOrStr] = Field(
        default=UNSET, alias="AutoAcceptSharedAttachments"
    )
    """Enable or disable automatic acceptance of attachment requests."""

    default_route_table_association: Optional[DefaultRouteTableAssociationModifyTransitGatewayOptionsOrStr] = Field(
        default=UNSET, alias="DefaultRouteTableAssociation"
    )
    """Enable or disable automatic association with the default association route table."""

    association_default_route_table_id: Optional[str] = Field(default=UNSET, alias="AssociationDefaultRouteTableId")
    """The ID of the default association route table."""

    default_route_table_propagation: Optional[DefaultRouteTablePropagationModifyTransitGatewayOptionsOrStr] = Field(
        default=UNSET, alias="DefaultRouteTablePropagation"
    )
    """Indicates whether resource attachments automatically propagate routes to the default propagation route table.
    Enabled by default. If defaultRouteTablePropagation is set to enable, Amazon Web Services Transit Gateway will
    create the default transit gateway route table."""

    propagation_default_route_table_id: Optional[str] = Field(default=UNSET, alias="PropagationDefaultRouteTableId")
    """The ID of the default propagation route table."""

    amazon_side_asn: Optional[int] = Field(default=UNSET, alias="AmazonSideAsn")
    """A private Autonomous System Number (ASN) for the Amazon side of a BGP session. The range is 64512 to 65534 for
    16-bit ASNs and 4200000000 to 4294967294 for 32-bit ASNs. The modify ASN operation is not allowed on a transit
    gateway if it has the following attachments: Dynamic VPN Static VPN Direct Connect Gateway Connect VPN Concentrator
    Client VPN You must first delete all transit gateway attachments configured prior to modifying the ASN on the
    transit gateway."""

    encryption_support: Optional[EncryptionSupportModifyTransitGatewayOptionsOrStr] = Field(
        default=UNSET, alias="EncryptionSupport"
    )
    """Enable or disable encryption support for VPC Encryption Control."""


class ModifyTransitGatewayOptionsDict(TypedDict):
    add_transit_gateway_cidr_blocks: NotRequired[list[str]]
    remove_transit_gateway_cidr_blocks: NotRequired[list[str]]
    vpn_ecmp_support: NotRequired[VpnEcmpSupportModifyTransitGatewayOptionsOrStr]
    dns_support: NotRequired[DnsSupportModifyTransitGatewayOptionsOrStr]
    security_group_referencing_support: NotRequired[SecurityGroupReferencingSupportOrStr]
    auto_accept_shared_attachments: NotRequired[AutoAcceptSharedAttachmentsModifyTransitGatewayOptionsOrStr]
    default_route_table_association: NotRequired[DefaultRouteTableAssociationModifyTransitGatewayOptionsOrStr]
    association_default_route_table_id: NotRequired[str]
    default_route_table_propagation: NotRequired[DefaultRouteTablePropagationModifyTransitGatewayOptionsOrStr]
    propagation_default_route_table_id: NotRequired[str]
    amazon_side_asn: NotRequired[int]
    encryption_support: NotRequired[EncryptionSupportModifyTransitGatewayOptionsOrStr]
