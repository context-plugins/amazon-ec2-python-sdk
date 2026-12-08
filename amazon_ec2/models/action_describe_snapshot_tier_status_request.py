from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeSnapshotTierStatusRequest(SdkBaseModel):
    action: Literal["DescribeSnapshotTierStatus"] = Field(default="DescribeSnapshotTierStatus", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. snapshot-id - The snapshot ID. volume-id - The ID of the volume the snapshot is for.
    last-tiering-operation - The state of the last archive or restore action. (archival-in-progress | archival-completed
    | archival-failed | permanent-restore-in-progress | permanent-restore-completed | permanent-restore-failed |
    temporary-restore-in-progress | temporary-restore-completed | temporary-restore-failed)"""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned from a previous paginated request. Pagination continues from the end of the items returned by
    the previous request."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination."""


class ActionDescribeSnapshotTierStatusRequestDict(TypedDict):
    action: Literal["DescribeSnapshotTierStatus"]
    version: Literal["2016-11-15"]
    filters: NotRequired[list[FilterDict]]
    dry_run: NotRequired[bool]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
