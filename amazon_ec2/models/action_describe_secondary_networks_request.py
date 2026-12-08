from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeSecondaryNetworksRequest(SdkBaseModel):
    action: Literal["DescribeSecondaryNetworks"] = Field(default="DescribeSecondaryNetworks", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. The following are the possible values: ipv4-cidr-block-association.association-id - The association
    ID for an IPv4 CIDR block associated with the secondary network. ipv4-cidr-block-association.cidr-block - An IPv4
    CIDR block associated with the secondary network. ipv4-cidr-block-association.state - The state of an IPv4 CIDR
    block associated with the secondary network. owner-id - The ID of the Amazon Web Services account that owns the
    secondary network. secondary-network-id - The ID of the secondary network. secondary-network-arn - The ARN of the
    secondary network. state - The stat"""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return with a single call. To retrieve the remaining results, make another call
    with the returned nextToken value."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""

    secondary_network_ids: Optional[list[str]] = Field(default=UNSET, alias="SecondaryNetworkIds")
    """The IDs of the secondary networks."""


class ActionDescribeSecondaryNetworksRequestDict(TypedDict):
    action: Literal["DescribeSecondaryNetworks"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    secondary_network_ids: NotRequired[list[str]]
