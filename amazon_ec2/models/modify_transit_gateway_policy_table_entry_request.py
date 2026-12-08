from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_request_policy_rule import TransitGatewayRequestPolicyRule, TransitGatewayRequestPolicyRuleDict


class ModifyTransitGatewayPolicyTableEntryRequest(SdkBaseModel):
    transit_gateway_policy_table_id: str = Field(alias="TransitGatewayPolicyTableId")
    """The ID of the transit gateway policy table."""

    policy_rule_number: str = Field(alias="PolicyRuleNumber")
    """The rule number of the policy table entry to modify."""

    policy_rule: Optional[TransitGatewayRequestPolicyRule] = Field(default=UNSET, alias="PolicyRule")
    target_route_table_id: Optional[str] = Field(default=UNSET, alias="TargetRouteTableId")
    """The ID of the transit gateway route table to use for traffic matching this rule."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ModifyTransitGatewayPolicyTableEntryRequestDict(TypedDict):
    transit_gateway_policy_table_id: str
    policy_rule_number: str
    policy_rule: NotRequired[TransitGatewayRequestPolicyRuleDict]
    target_route_table_id: NotRequired[str]
    dry_run: NotRequired[bool]
