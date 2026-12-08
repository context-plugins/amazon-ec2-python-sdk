from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeVpcEndpointServiceConfigurationsRequest(SdkBaseModel):
    action: Literal["DescribeVpcEndpointServiceConfigurations"] = Field(
        default="DescribeVpcEndpointServiceConfigurations", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    service_ids: Optional[list[str]] = Field(default=UNSET, alias="ServiceIds")
    """The IDs of the endpoint services."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. service-name - The name of the service. service-id - The ID of the service. service-state - The
    state of the service (Pending | Available | Deleting | Deleted | Failed). supported-ip-address-types - The IP
    address type (ipv4 | ipv6). tag: - The key/value combination of a tag assigned to the resource. Use the tag key in
    the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the
    key Owner and the value TeamA, specify tag:Owner for the filter name and TeamA for the filter value. tag-key - The
    key of a tag assigned to the resourc"""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return for the request in a single page. The remaining results of the initial
    request can be seen by sending another request with the returned NextToken value. This value can be between 5 and
    1,000; if MaxResults is given a value larger than 1,000, only 1,000 results are returned."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to retrieve the next page of results."""


class ActionDescribeVpcEndpointServiceConfigurationsRequestDict(TypedDict):
    action: Literal["DescribeVpcEndpointServiceConfigurations"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    service_ids: NotRequired[list[str]]
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
