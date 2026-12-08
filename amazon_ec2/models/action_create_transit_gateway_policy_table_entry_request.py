from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_request_policy_rule import TransitGatewayRequestPolicyRule, TransitGatewayRequestPolicyRuleDict


class ActionCreateTransitGatewayPolicyTableEntryRequest(SdkBaseModel):
    action: Literal["CreateTransitGatewayPolicyTableEntry"] = Field(
        default="CreateTransitGatewayPolicyTableEntry", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    transit_gateway_policy_table_id: str = Field(alias="TransitGatewayPolicyTableId")
    """The ID of the transit gateway policy table."""

    policy_rule_number: str = Field(alias="PolicyRuleNumber")
    """The rule number for the policy table entry. Lower rule numbers are evaluated first and take precedence."""

    policy_rule: Optional[TransitGatewayRequestPolicyRule] = Field(default=UNSET, alias="PolicyRule")
    target_route_table_id: str = Field(alias="TargetRouteTableId")
    """The ID of the transit gateway route table to use for traffic matching this rule."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionCreateTransitGatewayPolicyTableEntryRequestDict(TypedDict):
    action: Literal["CreateTransitGatewayPolicyTableEntry"]
    version: Literal["2016-11-15"]
    transit_gateway_policy_table_id: str
    policy_rule_number: str
    policy_rule: NotRequired[TransitGatewayRequestPolicyRuleDict]
    target_route_table_id: str
    dry_run: NotRequired[bool]
