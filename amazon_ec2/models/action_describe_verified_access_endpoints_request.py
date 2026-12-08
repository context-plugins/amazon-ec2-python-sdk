from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeVerifiedAccessEndpointsRequest(SdkBaseModel):
    action: Literal["DescribeVerifiedAccessEndpoints"] = Field(
        default="DescribeVerifiedAccessEndpoints", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    verified_access_endpoint_ids: Optional[list[str]] = Field(default=UNSET, alias="VerifiedAccessEndpointIds")
    """The ID of the Verified Access endpoint."""

    verified_access_instance_id: Optional[str] = Field(default=UNSET, alias="VerifiedAccessInstanceId")
    """The ID of the Verified Access instance."""

    verified_access_group_id: Optional[str] = Field(default=UNSET, alias="VerifiedAccessGroupId")
    """The ID of the Verified Access group."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return with a single call. To retrieve the remaining results, make another call
    with the returned nextToken value."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters. Filter names and values are case-sensitive."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDescribeVerifiedAccessEndpointsRequestDict(TypedDict):
    action: Literal["DescribeVerifiedAccessEndpoints"]
    version: Literal["2016-11-15"]
    verified_access_endpoint_ids: NotRequired[list[str]]
    verified_access_instance_id: NotRequired[str]
    verified_access_group_id: NotRequired[str]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    filters: NotRequired[list[FilterDict]]
    dry_run: NotRequired[bool]
