from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeInstanceConnectEndpointsRequest(SdkBaseModel):
    action: Literal["DescribeInstanceConnectEndpoints"] = Field(
        default="DescribeInstanceConnectEndpoints", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned from a previous paginated request. Pagination continues from the end of the items returned by
    the previous request."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters. instance-connect-endpoint-id - The ID of the EC2 Instance Connect Endpoint. state - The
    state of the EC2 Instance Connect Endpoint (create-in-progress | create-complete | create-failed |
    delete-in-progress | delete-complete | delete-failed). subnet-id - The ID of the subnet in which the EC2 Instance
    Connect Endpoint was created. tag: - The key/value combination of a tag assigned to the resource. Use the tag key in
    the filter name and the tag value as the filter value. For example, to find all resources that have a tag with the
    key Owner and the value TeamA, specify tag:Own"""

    instance_connect_endpoint_ids: Optional[list[str]] = Field(default=UNSET, alias="InstanceConnectEndpointIds")
    """One or more EC2 Instance Connect Endpoint IDs."""


class ActionDescribeInstanceConnectEndpointsRequestDict(TypedDict):
    action: Literal["DescribeInstanceConnectEndpoints"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    filters: NotRequired[list[FilterDict]]
    instance_connect_endpoint_ids: NotRequired[list[str]]
