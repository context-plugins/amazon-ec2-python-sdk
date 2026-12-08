from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeServiceLinkVirtualInterfacesRequest(SdkBaseModel):
    action: Literal["DescribeServiceLinkVirtualInterfaces"] = Field(
        default="DescribeServiceLinkVirtualInterfaces", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    service_link_virtual_interface_ids: Optional[list[str]] = Field(
        default=UNSET, alias="ServiceLinkVirtualInterfaceIds"
    )
    """The IDs of the service link virtual interfaces."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters to use for narrowing down the request. The following filters are supported: outpost-lag-id - The ID
    of the Outpost LAG. outpost-arn - The Outpost ARN. owner-id - The ID of the Amazon Web Services account that owns
    the service link virtual interface. state - The state of the Outpost LAG. vlan - The ID of the address pool.
    service-link-virtual-interface-id - The ID of the service link virtual interface. local-gateway-virtual-interface-id
    - The ID of the local gateway virtual interface."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return with a single call. To retrieve the remaining results, make another call
    with the returned nextToken value."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDescribeServiceLinkVirtualInterfacesRequestDict(TypedDict):
    action: Literal["DescribeServiceLinkVirtualInterfaces"]
    version: Literal["2016-11-15"]
    service_link_virtual_interface_ids: NotRequired[list[str]]
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    dry_run: NotRequired[bool]
