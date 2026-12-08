from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.appliance_mode_support_variant_vsasqk import ApplianceModeSupportVariantVsasqkOrStr
from .enums.dns_support_variant_bgusuy import DnsSupportVariantBgusuyOrStr
from .enums.ipv6_support_create_transit_gateway_vpc_attachment_request_options import (
    Ipv6SupportCreateTransitGatewayVpcAttachmentRequestOptionsOrStr,
)
from .enums.security_group_referencing_support_create_transit_gateway_vpc_attachment_request_options import (
    SecurityGroupReferencingSupportCreateTransitGatewayVpcAttachmentRequestOptionsOrStr,
)


class CreateTransitGatewayVpcAttachmentRequestOptions(SdkBaseModel):
    dns_support: Optional[DnsSupportVariantBgusuyOrStr] = Field(default=UNSET, alias="DnsSupport")
    """Enable or disable DNS support. The default is enable."""

    security_group_referencing_support: Optional[
        SecurityGroupReferencingSupportCreateTransitGatewayVpcAttachmentRequestOptionsOrStr
    ] = Field(default=UNSET, alias="SecurityGroupReferencingSupport")
    """Enables you to reference a security group across VPCs attached to a transit gateway to simplify security group
    management. This option is set to enable by default. However, at the transit gateway level the default is set to
    disable. For more information about security group referencing, see Security group referencing in the Amazon Web
    Services Transit Gateways Guide."""

    ipv6_support: Optional[Ipv6SupportCreateTransitGatewayVpcAttachmentRequestOptionsOrStr] = Field(
        default=UNSET, alias="Ipv6Support"
    )
    """Specifies whether IPv6 support is enabled for the attachment. When enabled, the transit gateway network interface
    receives an IPv6 address. When you enable route propagation, IPv6 VPC CIDRs propagate to the transit gateway route
    tables. When disabled, the network interface does not receive an IPv6 address, and IPv6 routes do not propagate. The
    setting does not filter IPv6 traffic. The default is disable."""

    appliance_mode_support: Optional[ApplianceModeSupportVariantVsasqkOrStr] = Field(
        default=UNSET, alias="ApplianceModeSupport"
    )
    """Enable or disable support for appliance mode. If enabled, a traffic flow between a source and destination uses
    the same Availability Zone for the VPC attachment for the lifetime of that flow. The default is disable."""


class CreateTransitGatewayVpcAttachmentRequestOptionsDict(TypedDict):
    dns_support: NotRequired[DnsSupportVariantBgusuyOrStr]
    security_group_referencing_support: NotRequired[
        SecurityGroupReferencingSupportCreateTransitGatewayVpcAttachmentRequestOptionsOrStr
    ]
    ipv6_support: NotRequired[Ipv6SupportCreateTransitGatewayVpcAttachmentRequestOptionsOrStr]
    appliance_mode_support: NotRequired[ApplianceModeSupportVariantVsasqkOrStr]
