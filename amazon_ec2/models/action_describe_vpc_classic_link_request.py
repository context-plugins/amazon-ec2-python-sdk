from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeVpcClassicLinkRequest(SdkBaseModel):
    action: Literal["DescribeVpcClassicLink"] = Field(default="DescribeVpcClassicLink", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    vpc_ids: Optional[list[str]] = Field(default=UNSET, alias="VpcIds")
    """The VPCs for which you want to describe the ClassicLink status."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. is-classic-link-enabled - Whether the VPC is enabled for ClassicLink (true | false). tag - The
    key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the
    filter value. For example, to find all resources that have a tag with the key Owner and the value TeamA, specify
    tag:Owner for the filter name and TeamA for the filter value. tag-key - The key of a tag assigned to the resource.
    Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value."""


class ActionDescribeVpcClassicLinkRequestDict(TypedDict):
    action: Literal["DescribeVpcClassicLink"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    vpc_ids: NotRequired[list[str]]
    filters: NotRequired[list[FilterDict]]
