from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeLockedSnapshotsRequest(SdkBaseModel):
    action: Literal["DescribeLockedSnapshots"] = Field(default="DescribeLockedSnapshots", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. lock-state - The state of the snapshot lock (compliance-cooloff | governance | compliance |
    expired)."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned from a previous paginated request. Pagination continues from the end of the items returned by
    the previous request."""

    snapshot_ids: Optional[list[str]] = Field(default=UNSET, alias="SnapshotIds")
    """The IDs of the snapshots for which to view the lock status."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDescribeLockedSnapshotsRequestDict(TypedDict):
    action: Literal["DescribeLockedSnapshots"]
    version: Literal["2016-11-15"]
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    snapshot_ids: NotRequired[list[str]]
    dry_run: NotRequired[bool]
