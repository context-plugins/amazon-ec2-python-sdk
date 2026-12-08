from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeVpcEndpointServicesRequest(SdkBaseModel):
    action: Literal["DescribeVpcEndpointServices"] = Field(default="DescribeVpcEndpointServices", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    service_names: Optional[list[str]] = Field(default=UNSET, alias="ServiceNames")
    """The service names."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. owner - The ID or alias of the Amazon Web Services account that owns the service. service-name - The
    name of the service. service-region - The Region of the service. service-type - The type of service (Interface |
    Gateway | GatewayLoadBalancer). supported-ip-address-types - The IP address type (ipv4 | ipv6). tag: - The key/value
    combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter
    value. For example, to find all resources that have a tag with the key Owner and the value TeamA, specify tag:Owner
    for the filter name and Te"""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. The request returns a token that you can specify in a
    subsequent call to get the next set of results. Constraint: If the value is greater than 1,000, we return only 1,000
    items."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of items to return. (You received this token from a prior call.)"""

    service_regions: Optional[list[str]] = Field(default=UNSET, alias="ServiceRegions")
    """The service Regions."""


class ActionDescribeVpcEndpointServicesRequestDict(TypedDict):
    action: Literal["DescribeVpcEndpointServices"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    service_names: NotRequired[list[str]]
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    service_regions: NotRequired[list[str]]
