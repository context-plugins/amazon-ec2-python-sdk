from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.nat_gateway_support_variant_nycemj import NatGatewaySupportVariantNycemjOrStr
from .enums.nat_system_route_support import NatSystemRouteSupportOrStr
from .transit_gateway_nat_rule import TransitGatewayNatRule, TransitGatewayNatRuleDict


class ModifyTransitGatewayAttachmentNatConfigurationResult(SdkBaseModel):
    transit_gateway_attachment_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayAttachmentId")
    """The ID of the transit gateway attachment."""

    nat_gateway_support: Optional[NatGatewaySupportVariantNycemjOrStr] = Field(default=UNSET, alias="NatGatewaySupport")
    """The state of NAT gateway support for the attachment."""

    nat_system_route_support: Optional[NatSystemRouteSupportOrStr] = Field(default=UNSET, alias="NatSystemRouteSupport")
    """Specifies whether the transit gateway installs routes for the NAT CIDRs in the route tables to which the
    attachment propagates."""

    nat_gateway_rules: Optional[list[TransitGatewayNatRule]] = Field(default=UNSET, alias="NatGatewayRules")
    """The NAT gateway rules for the attachment."""


class ModifyTransitGatewayAttachmentNatConfigurationResultDict(TypedDict):
    transit_gateway_attachment_id: NotRequired[str]
    nat_gateway_support: NotRequired[NatGatewaySupportVariantNycemjOrStr]
    nat_system_route_support: NotRequired[NatSystemRouteSupportOrStr]
    nat_gateway_rules: NotRequired[list[TransitGatewayNatRuleDict]]
