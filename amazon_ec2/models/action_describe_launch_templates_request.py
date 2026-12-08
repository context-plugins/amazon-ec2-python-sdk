from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeLaunchTemplatesRequest(SdkBaseModel):
    action: Literal["DescribeLaunchTemplates"] = Field(default="DescribeLaunchTemplates", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    launch_template_ids: Optional[list[str]] = Field(default=UNSET, alias="LaunchTemplateIds")
    """One or more launch template IDs."""

    launch_template_names: Optional[list[str]] = Field(default=UNSET, alias="LaunchTemplateNames")
    """One or more launch template names."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters. create-time - The time the launch template was created. launch-template-name - The name of
    the launch template. tag: - The key/value combination of a tag assigned to the resource. Use the tag key in the
    filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key
    Owner and the value TeamA, specify tag:Owner for the filter name and TeamA for the filter value. tag-key - The key
    of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key,
    regardless of the tag value."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to request the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return in a single call. To retrieve the remaining results, make another call
    with the returned NextToken value. This value can be between 1 and 200."""

    include_managed_resources: Optional[bool] = Field(default=UNSET, alias="IncludeManagedResources")
    """Indicates whether to include managed resources in the output. If this parameter is set to true, the output
    includes resources that are managed by Amazon Web Services services, even if managed resource visibility is set to
    hidden."""


class ActionDescribeLaunchTemplatesRequestDict(TypedDict):
    action: Literal["DescribeLaunchTemplates"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    launch_template_ids: NotRequired[list[str]]
    launch_template_names: NotRequired[list[str]]
    filters: NotRequired[list[FilterDict]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    include_managed_resources: NotRequired[bool]
