from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.nat_gateway_support_enable import NatGatewaySupportEnableOrStr
from .enums.nat_system_route_support_variant_bvlxgm import NatSystemRouteSupportVariantBvlxgmOrStr
from .transit_gateway_nat_rule_request import TransitGatewayNatRuleRequest, TransitGatewayNatRuleRequestDict


class ActionModifyTransitGatewayAttachmentNatConfigurationRequest(SdkBaseModel):
    action: Literal["ModifyTransitGatewayAttachmentNatConfiguration"] = Field(
        default="ModifyTransitGatewayAttachmentNatConfiguration", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    transit_gateway_attachment_id: str = Field(alias="TransitGatewayAttachmentId")
    """The ID of the transit gateway attachment."""

    nat_gateway_support: Optional[NatGatewaySupportEnableOrStr] = Field(default=UNSET, alias="NatGatewaySupport")
    """Specifies whether to enable or disable NAT gateway support for the attachment. To enable NAT gateway support, the
    attachment must have at least one NAT gateway rule. You can't modify the NAT configuration while NAT gateway support
    is enabling or disabling. If you omit this parameter, the current value doesn't change."""

    nat_system_route_support: Optional[NatSystemRouteSupportVariantBvlxgmOrStr] = Field(
        default=UNSET, alias="NatSystemRouteSupport"
    )
    """Specifies whether the transit gateway installs routes for the NAT CIDRs in the route tables to which the
    attachment propagates. For VPC attachments, the transit gateway always installs these routes. You can enable or
    disable this option only for Amazon Web Services Direct Connect gateway attachments and Site-to-Site VPN attachments
    that use dynamic routing. For these attachments, the default is enable. If you omit this parameter, the current
    value doesn't change."""

    nat_gateway_rules: Optional[list[TransitGatewayNatRuleRequest]] = Field(default=UNSET, alias="NatGatewayRules")
    """The NAT gateway rules for the attachment. The rules that you specify replace all existing NAT gateway rules for
    the attachment. You can specify up to 50 rules for an attachment. If you omit this parameter, the existing rules
    don't change. To remove all rules, use ResetNatGatewayRules."""

    reset_nat_gateway_rules: Optional[bool] = Field(default=UNSET, alias="ResetNatGatewayRules")
    """Specifies whether to remove all NAT gateway rules from the attachment. If you omit this parameter, the transit
    gateway doesn't remove any rules. You can't specify this parameter together with NatGatewayRules. Because you can't
    enable NAT gateway support without rules, also set NatGatewaySupport to disable in the same request if NAT gateway
    support is currently enabled."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionModifyTransitGatewayAttachmentNatConfigurationRequestDict(TypedDict):
    action: Literal["ModifyTransitGatewayAttachmentNatConfiguration"]
    version: Literal["2016-11-15"]
    transit_gateway_attachment_id: str
    nat_gateway_support: NotRequired[NatGatewaySupportEnableOrStr]
    nat_system_route_support: NotRequired[NatSystemRouteSupportVariantBvlxgmOrStr]
    nat_gateway_rules: NotRequired[list[TransitGatewayNatRuleRequestDict]]
    reset_nat_gateway_rules: NotRequired[bool]
    dry_run: NotRequired[bool]
