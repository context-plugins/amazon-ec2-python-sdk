from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.appliance_mode_support import ApplianceModeSupportOrStr
from .enums.dns_support_transit_gateway_options import DnsSupportTransitGatewayOptionsOrStr
from .enums.ipv6_support import Ipv6SupportOrStr
from .enums.security_group_referencing_support_amazon_elastic_compute_cloud_transit_gateway_vpc_attachment_api import (
    SecurityGroupReferencingSupportAmazonElasticComputeCloudTransitGatewayVpcAttachmentApiOrStr,
)


class TransitGatewayVpcAttachmentOptions(SdkBaseModel):
    dns_support: Optional[DnsSupportTransitGatewayOptionsOrStr] = Field(default=UNSET, alias="DnsSupport")
    """Indicates whether DNS support is enabled."""

    security_group_referencing_support: Optional[
        SecurityGroupReferencingSupportAmazonElasticComputeCloudTransitGatewayVpcAttachmentApiOrStr
    ] = Field(default=UNSET, alias="SecurityGroupReferencingSupport")
    """Enables you to reference a security group across VPCs attached to a transit gateway to simplify security group
    management. This option is enabled by default. For more information about security group referencing, see Security
    group referencing in the Amazon Web Services Transit Gateways Guide."""

    ipv6_support: Optional[Ipv6SupportOrStr] = Field(default=UNSET, alias="Ipv6Support")
    """Indicates whether IPv6 support is disabled."""

    appliance_mode_support: Optional[ApplianceModeSupportOrStr] = Field(default=UNSET, alias="ApplianceModeSupport")
    """Indicates whether appliance mode support is enabled."""


class TransitGatewayVpcAttachmentOptionsDict(TypedDict):
    dns_support: NotRequired[DnsSupportTransitGatewayOptionsOrStr]
    security_group_referencing_support: NotRequired[
        SecurityGroupReferencingSupportAmazonElasticComputeCloudTransitGatewayVpcAttachmentApiOrStr
    ]
    ipv6_support: NotRequired[Ipv6SupportOrStr]
    appliance_mode_support: NotRequired[ApplianceModeSupportOrStr]
