from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .encryption_support_amazon_elastic_compute_cloud_transit_gateway_api import (
    EncryptionSupportAmazonElasticComputeCloudTransitGatewayApi,
    EncryptionSupportAmazonElasticComputeCloudTransitGatewayApiDict,
)
from .enums.auto_accept_shared_attachments_transit_gateway_options import (
    AutoAcceptSharedAttachmentsTransitGatewayOptionsOrStr,
)
from .enums.default_route_table_association_transit_gateway_options import (
    DefaultRouteTableAssociationTransitGatewayOptionsOrStr,
)
from .enums.default_route_table_propagation_transit_gateway_options import (
    DefaultRouteTablePropagationTransitGatewayOptionsOrStr,
)
from .enums.dns_support_transit_gateway_options import DnsSupportTransitGatewayOptionsOrStr
from .enums.multicast_support import MulticastSupportOrStr
from .enums.security_group_referencing_support_transit_gateway_options import (
    SecurityGroupReferencingSupportTransitGatewayOptionsOrStr,
)
from .enums.vpn_ecmp_support_transit_gateway_options import VpnEcmpSupportTransitGatewayOptionsOrStr


class TransitGatewayOptions(SdkBaseModel):
    amazon_side_asn: Optional[int] = Field(default=UNSET, alias="AmazonSideAsn")
    """A private Autonomous System Number (ASN) for the Amazon side of a BGP session. The range is 64512 to 65534 for
    16-bit ASNs and 4200000000 to 4294967294 for 32-bit ASNs."""

    transit_gateway_cidr_blocks: Optional[list[str]] = Field(default=UNSET, alias="TransitGatewayCidrBlocks")
    """The transit gateway CIDR blocks."""

    auto_accept_shared_attachments: Optional[AutoAcceptSharedAttachmentsTransitGatewayOptionsOrStr] = Field(
        default=UNSET, alias="AutoAcceptSharedAttachments"
    )
    """Indicates whether attachment requests are automatically accepted."""

    default_route_table_association: Optional[DefaultRouteTableAssociationTransitGatewayOptionsOrStr] = Field(
        default=UNSET, alias="DefaultRouteTableAssociation"
    )
    """Indicates whether resource attachments are automatically associated with the default association route table.
    Enabled by default. Either defaultRouteTableAssociation or defaultRouteTablePropagation must be set to enable for
    Amazon Web Services Transit Gateway to create the default transit gateway route table."""

    association_default_route_table_id: Optional[str] = Field(default=UNSET, alias="AssociationDefaultRouteTableId")
    """The ID of the default association route table."""

    default_route_table_propagation: Optional[DefaultRouteTablePropagationTransitGatewayOptionsOrStr] = Field(
        default=UNSET, alias="DefaultRouteTablePropagation"
    )
    """Indicates whether resource attachments automatically propagate routes to the default propagation route table.
    Enabled by default. If defaultRouteTablePropagation is set to enable, Amazon Web Services Transit Gateway creates
    the default transit gateway route table."""

    propagation_default_route_table_id: Optional[str] = Field(default=UNSET, alias="PropagationDefaultRouteTableId")
    """The ID of the default propagation route table."""

    vpn_ecmp_support: Optional[VpnEcmpSupportTransitGatewayOptionsOrStr] = Field(default=UNSET, alias="VpnEcmpSupport")
    """Indicates whether Equal Cost Multipath Protocol support is enabled."""

    dns_support: Optional[DnsSupportTransitGatewayOptionsOrStr] = Field(default=UNSET, alias="DnsSupport")
    """Indicates whether DNS support is enabled."""

    security_group_referencing_support: Optional[SecurityGroupReferencingSupportTransitGatewayOptionsOrStr] = Field(
        default=UNSET, alias="SecurityGroupReferencingSupport"
    )
    """Enables you to reference a security group across VPCs attached to a transit gateway to simplify security group
    management. This option is disabled by default."""

    multicast_support: Optional[MulticastSupportOrStr] = Field(default=UNSET, alias="MulticastSupport")
    """Indicates whether multicast is enabled on the transit gateway"""

    encryption_support: Optional[EncryptionSupportAmazonElasticComputeCloudTransitGatewayApi] = Field(
        default=UNSET, alias="EncryptionSupport"
    )


class TransitGatewayOptionsDict(TypedDict):
    amazon_side_asn: NotRequired[int]
    transit_gateway_cidr_blocks: NotRequired[list[str]]
    auto_accept_shared_attachments: NotRequired[AutoAcceptSharedAttachmentsTransitGatewayOptionsOrStr]
    default_route_table_association: NotRequired[DefaultRouteTableAssociationTransitGatewayOptionsOrStr]
    association_default_route_table_id: NotRequired[str]
    default_route_table_propagation: NotRequired[DefaultRouteTablePropagationTransitGatewayOptionsOrStr]
    propagation_default_route_table_id: NotRequired[str]
    vpn_ecmp_support: NotRequired[VpnEcmpSupportTransitGatewayOptionsOrStr]
    dns_support: NotRequired[DnsSupportTransitGatewayOptionsOrStr]
    security_group_referencing_support: NotRequired[SecurityGroupReferencingSupportTransitGatewayOptionsOrStr]
    multicast_support: NotRequired[MulticastSupportOrStr]
    encryption_support: NotRequired[EncryptionSupportAmazonElasticComputeCloudTransitGatewayApiDict]
