from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeClientVpnTargetNetworksRequest(SdkBaseModel):
    action: Literal["DescribeClientVpnTargetNetworks"] = Field(
        default="DescribeClientVpnTargetNetworks", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    client_vpn_endpoint_id: str = Field(alias="ClientVpnEndpointId")
    """The ID of the Client VPN endpoint."""

    association_ids: Optional[list[str]] = Field(default=UNSET, alias="AssociationIds")
    """The IDs of the target network associations."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return for the request in a single page. The remaining results can be seen by
    sending another request with the nextToken value."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to retrieve the next page of results."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters. Filter names and values are case-sensitive. association-id - The ID of the association.
    target-network-id - The ID of the subnet specified as the target network. vpc-id - The ID of the VPC in which the
    target network is located."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDescribeClientVpnTargetNetworksRequestDict(TypedDict):
    action: Literal["DescribeClientVpnTargetNetworks"]
    version: Literal["2016-11-15"]
    client_vpn_endpoint_id: str
    association_ids: NotRequired[list[str]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    filters: NotRequired[list[FilterDict]]
    dry_run: NotRequired[bool]
