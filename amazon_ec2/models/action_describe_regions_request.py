from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeRegionsRequest(SdkBaseModel):
    action: Literal["DescribeRegions"] = Field(default="DescribeRegions", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    region_names: Optional[list[str]] = Field(default=UNSET, alias="RegionNames")
    """The names of the Regions. You can specify any Regions, whether they are enabled and disabled for your account."""

    all_regions: Optional[bool] = Field(default=UNSET, alias="AllRegions")
    """Indicates whether to display all Regions, including Regions that are disabled for your account."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. endpoint - The endpoint of the Region (for example, ec2.us-east-1.amazonaws.com). opt-in-status -
    The opt-in status of the Region (opt-in-not-required | opted-in | not-opted-in). region-name - The name of the
    Region (for example, us-east-1)."""


class ActionDescribeRegionsRequestDict(TypedDict):
    action: Literal["DescribeRegions"]
    version: Literal["2016-11-15"]
    region_names: NotRequired[list[str]]
    all_regions: NotRequired[bool]
    dry_run: NotRequired[bool]
    filters: NotRequired[list[FilterDict]]
