from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionGetTransitGatewayPolicyTableEntriesRequest(SdkBaseModel):
    action: Literal["GetTransitGatewayPolicyTableEntries"] = Field(
        default="GetTransitGatewayPolicyTableEntries", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    transit_gateway_policy_table_id: str = Field(alias="TransitGatewayPolicyTableId")
    """The ID of the transit gateway policy table."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters. The possible values are: policy-rule-number - The rule number for the transit gateway policy
    table entry. target-route-table-id - The ID of the target route table. policy-rule.source-ip - The source CIDR block
    for the policy rule. policy-rule.destination-ip - The destination CIDR block for the policy rule.
    policy-rule.source-port - The source port or port range for the policy rule. policy-rule.destination-port - The
    destination port or port range for the policy rule. policy-rule.protocol - The protocol for the policy rule.
    policy-rule.meta-data.key - The metadata key for t"""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return with a single call. To retrieve the remaining results, make another call
    with the returned nextToken value."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionGetTransitGatewayPolicyTableEntriesRequestDict(TypedDict):
    action: Literal["GetTransitGatewayPolicyTableEntries"]
    version: Literal["2016-11-15"]
    transit_gateway_policy_table_id: str
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    dry_run: NotRequired[bool]
