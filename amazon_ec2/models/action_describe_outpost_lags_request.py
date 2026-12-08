from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeOutpostLagsRequest(SdkBaseModel):
    action: Literal["DescribeOutpostLags"] = Field(default="DescribeOutpostLags", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    outpost_lag_ids: Optional[list[str]] = Field(default=UNSET, alias="OutpostLagIds")
    """The IDs of the Outpost LAGs."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters to use for narrowing down the request. The following filters are supported:
    service-link-virtual-interface-id - The ID of the service link virtual interface. service-link-virtual-interface-arn
    - The ARN of the service link virtual interface. outpost-id - The Outpost ID. outpost-arn - The Outpost ARN.
    owner-id - The ID of the Amazon Web Services account that owns the service link virtual interface. vlan - The ID of
    the address pool. local-address - The local address. peer-address - The peer address. peer-bgp-asn - The peer BGP
    ASN. outpost-lag-id - The Outpost LAG ID. configuration-"""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return with a single call. To retrieve the remaining results, make another call
    with the returned nextToken value."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDescribeOutpostLagsRequestDict(TypedDict):
    action: Literal["DescribeOutpostLags"]
    version: Literal["2016-11-15"]
    outpost_lag_ids: NotRequired[list[str]]
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    dry_run: NotRequired[bool]
