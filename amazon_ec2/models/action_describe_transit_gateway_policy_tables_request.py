from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeTransitGatewayPolicyTablesRequest(SdkBaseModel):
    action: Literal["DescribeTransitGatewayPolicyTables"] = Field(
        default="DescribeTransitGatewayPolicyTables", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    transit_gateway_policy_table_ids: Optional[list[str]] = Field(default=UNSET, alias="TransitGatewayPolicyTableIds")
    """The IDs of the transit gateway policy tables."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters associated with the transit gateway policy table."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return with a single call. To retrieve the remaining results, make another call
    with the returned nextToken value."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDescribeTransitGatewayPolicyTablesRequestDict(TypedDict):
    action: Literal["DescribeTransitGatewayPolicyTables"]
    version: Literal["2016-11-15"]
    transit_gateway_policy_table_ids: NotRequired[list[str]]
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    dry_run: NotRequired[bool]
