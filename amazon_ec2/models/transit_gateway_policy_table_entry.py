from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_amazon_elastic_compute_cloud_transit_gateway_policy_table_entry_api import (
    StateAmazonElasticComputeCloudTransitGatewayPolicyTableEntryApiOrStr,
)
from .transit_gateway_policy_rule import TransitGatewayPolicyRule, TransitGatewayPolicyRuleDict


class TransitGatewayPolicyTableEntry(SdkBaseModel):
    policy_rule_number: Optional[str] = Field(default=UNSET, alias="PolicyRuleNumber")
    """The rule number for the transit gateway policy table entry."""

    policy_rule: Optional[TransitGatewayPolicyRule] = Field(default=UNSET, alias="PolicyRule")
    target_route_table_id: Optional[str] = Field(default=UNSET, alias="TargetRouteTableId")
    """The ID of the target route table."""

    state: Optional[StateAmazonElasticComputeCloudTransitGatewayPolicyTableEntryApiOrStr] = Field(
        default=UNSET, alias="State"
    )
    """The state of the transit gateway policy table entry."""


class TransitGatewayPolicyTableEntryDict(TypedDict):
    policy_rule_number: NotRequired[str]
    policy_rule: NotRequired[TransitGatewayPolicyRuleDict]
    target_route_table_id: NotRequired[str]
    state: NotRequired[StateAmazonElasticComputeCloudTransitGatewayPolicyTableEntryApiOrStr]
