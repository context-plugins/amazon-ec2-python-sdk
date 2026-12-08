from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeVolumesRequest(SdkBaseModel):
    action: Literal["DescribeVolumes"] = Field(default="DescribeVolumes", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    volume_ids: Optional[list[str]] = Field(default=UNSET, alias="VolumeIds")
    """The volume IDs. If not specified, then all volumes are included in the response."""

    include_managed_resources: Optional[bool] = Field(default=UNSET, alias="IncludeManagedResources")
    """Indicates whether to include managed resources in the output. If this parameter is set to true, the output
    includes resources that are managed by Amazon Web Services services, even if managed resource visibility is set to
    hidden."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. attachment.attach-time - The time stamp when the attachment initiated.
    attachment.delete-on-termination - Whether the volume is deleted on instance termination. attachment.device - The
    device name specified in the block device mapping (for example, /dev/sda1). attachment.instance-id - The ID of the
    instance the volume is attached to. attachment.status - The attachment state (attaching | attached | detaching).
    availability-zone - The Availability Zone in which the volume was created. availability-zone-id - The ID of the
    Availability Zone in which the volume was created. create-time"""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned from a previous paginated request. Pagination continues from the end of the items returned by
    the previous request."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination."""


class ActionDescribeVolumesRequestDict(TypedDict):
    action: Literal["DescribeVolumes"]
    version: Literal["2016-11-15"]
    volume_ids: NotRequired[list[str]]
    include_managed_resources: NotRequired[bool]
    dry_run: NotRequired[bool]
    filters: NotRequired[list[FilterDict]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
