from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeLaunchTemplateVersionsRequest(SdkBaseModel):
    action: Literal["DescribeLaunchTemplateVersions"] = Field(default="DescribeLaunchTemplateVersions", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    launch_template_id: Optional[str] = Field(default=UNSET, alias="LaunchTemplateId")
    """The ID of the launch template. To describe one or more versions of a specified launch template, you must specify
    either the launch template ID or the launch template name, but not both. To describe all the latest or default
    launch template versions in your account, you must omit this parameter."""

    launch_template_name: Optional[str] = Field(default=UNSET, alias="LaunchTemplateName")
    """The name of the launch template. To describe one or more versions of a specified launch template, you must
    specify either the launch template name or the launch template ID, but not both. To describe all the latest or
    default launch template versions in your account, you must omit this parameter."""

    versions: Optional[list[str]] = Field(default=UNSET, alias="Versions")
    """One or more versions of the launch template. Valid values depend on whether you are describing a specified launch
    template (by ID or name) or all launch templates in your account. To describe one or more versions of a specified
    launch template, valid values are $Latest, $Default, and numbers. To describe all launch templates in your account
    that are defined as the latest version, the valid value is $Latest. To describe all launch templates in your account
    that are defined as the default version, the valid value is $Default. You can specify $Latest and $Default in the
    same request. You cannot s"""

    min_version: Optional[str] = Field(default=UNSET, alias="MinVersion")
    """The version number after which to describe launch template versions."""

    max_version: Optional[str] = Field(default=UNSET, alias="MaxVersion")
    """The version number up to which to describe launch template versions."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to request the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return in a single call. To retrieve the remaining results, make another call
    with the returned NextToken value. This value can be between 1 and 200."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters. create-time - The time the launch template version was created. ebs-optimized - A boolean
    that indicates whether the instance is optimized for Amazon EBS I/O. http-endpoint - Indicates whether the HTTP
    metadata endpoint on your instances is enabled (enabled | disabled). http-protocol-ipv4 - Indicates whether the IPv4
    endpoint for the instance metadata service is enabled (enabled | disabled). host-resource-group-arn - The ARN of the
    host resource group in which to launch the instances. http-tokens - The state of token usage for your instance
    metadata requests (optional | re"""

    resolve_alias: Optional[bool] = Field(default=UNSET, alias="ResolveAlias")
    """If true, and if a Systems Manager parameter is specified for ImageId, the AMI ID is displayed in the response for
    imageId. If false, and if a Systems Manager parameter is specified for ImageId, the parameter is displayed in the
    response for imageId. For more information, see Use a Systems Manager parameter instead of an AMI ID in the Amazon
    EC2 User Guide. Default: false"""

    include_managed_resources: Optional[bool] = Field(default=UNSET, alias="IncludeManagedResources")
    """Indicates whether to include managed resources in the output. If this parameter is set to true, the output
    includes resources that are managed by Amazon Web Services services, even if managed resource visibility is set to
    hidden."""


class ActionDescribeLaunchTemplateVersionsRequestDict(TypedDict):
    action: Literal["DescribeLaunchTemplateVersions"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    launch_template_id: NotRequired[str]
    launch_template_name: NotRequired[str]
    versions: NotRequired[list[str]]
    min_version: NotRequired[str]
    max_version: NotRequired[str]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    filters: NotRequired[list[FilterDict]]
    resolve_alias: NotRequired[bool]
    include_managed_resources: NotRequired[bool]
