from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeleteTransitGatewayPolicyTableEntryRequest(SdkBaseModel):
    action: Literal["DeleteTransitGatewayPolicyTableEntry"] = Field(
        default="DeleteTransitGatewayPolicyTableEntry", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    transit_gateway_policy_table_id: str = Field(alias="TransitGatewayPolicyTableId")
    """The ID of the transit gateway policy table."""

    policy_rule_number: str = Field(alias="PolicyRuleNumber")
    """The rule number of the policy table entry to delete."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDeleteTransitGatewayPolicyTableEntryRequestDict(TypedDict):
    action: Literal["DeleteTransitGatewayPolicyTableEntry"]
    version: Literal["2016-11-15"]
    transit_gateway_policy_table_id: str
    policy_rule_number: str
    dry_run: NotRequired[bool]
