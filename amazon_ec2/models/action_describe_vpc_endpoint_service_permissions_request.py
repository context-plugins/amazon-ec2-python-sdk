from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeVpcEndpointServicePermissionsRequest(SdkBaseModel):
    action: Literal["DescribeVpcEndpointServicePermissions"] = Field(
        default="DescribeVpcEndpointServicePermissions", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    service_id: str = Field(alias="ServiceId")
    """The ID of the service."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. principal - The ARN of the principal. principal-type - The principal type (All | Service |
    OrganizationUnit | Account | User | Role)."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return for the request in a single page. The remaining results of the initial
    request can be seen by sending another request with the returned NextToken value. This value can be between 5 and
    1,000; if MaxResults is given a value larger than 1,000, only 1,000 results are returned."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to retrieve the next page of results."""


class ActionDescribeVpcEndpointServicePermissionsRequestDict(TypedDict):
    action: Literal["DescribeVpcEndpointServicePermissions"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    service_id: str
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
