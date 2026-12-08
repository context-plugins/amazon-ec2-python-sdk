from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeVerifiedAccessInstanceLoggingConfigurationsRequest(SdkBaseModel):
    action: Literal["DescribeVerifiedAccessInstanceLoggingConfigurations"] = Field(
        default="DescribeVerifiedAccessInstanceLoggingConfigurations", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    verified_access_instance_ids: Optional[list[str]] = Field(default=UNSET, alias="VerifiedAccessInstanceIds")
    """The IDs of the Verified Access instances."""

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


class ActionDescribeVerifiedAccessInstanceLoggingConfigurationsRequestDict(TypedDict):
    action: Literal["DescribeVerifiedAccessInstanceLoggingConfigurations"]
    version: Literal["2016-11-15"]
    verified_access_instance_ids: NotRequired[list[str]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    filters: NotRequired[list[FilterDict]]
    dry_run: NotRequired[bool]
