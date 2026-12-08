from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeVolumesModificationsRequest(SdkBaseModel):
    action: Literal["DescribeVolumesModifications"] = Field(default="DescribeVolumesModifications", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    volume_ids: Optional[list[str]] = Field(default=UNSET, alias="VolumeIds")
    """The IDs of the volumes."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. modification-state - The current modification state (modifying | optimizing | completed | failed).
    original-iops - The original IOPS rate of the volume. original-size - The original size of the volume, in GiB.
    original-volume-type - The original volume type of the volume (standard | io1 | io2 | gp2 | sc1 | st1).
    originalMultiAttachEnabled - Indicates whether Multi-Attach support was enabled (true | false). start-time - The
    modification start time. target-iops - The target IOPS rate of the volume. target-size - The target size of the
    volume, in GiB. target-volume-type - The target"""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned from a previous paginated request. Pagination continues from the end of the items returned by
    the previous request."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results (up to a limit of 500) to be returned in a paginated request. For more information,
    see Pagination."""

    include_managed_resources: Optional[bool] = Field(default=UNSET, alias="IncludeManagedResources")
    """Indicates whether to include managed resources in the output. If this parameter is set to true, the output
    includes resources that are managed by Amazon Web Services services, even if managed resource visibility is set to
    hidden."""


class ActionDescribeVolumesModificationsRequestDict(TypedDict):
    action: Literal["DescribeVolumesModifications"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    volume_ids: NotRequired[list[str]]
    filters: NotRequired[list[FilterDict]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    include_managed_resources: NotRequired[bool]
