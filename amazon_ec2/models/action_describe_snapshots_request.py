from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeSnapshotsRequest(SdkBaseModel):
    action: Literal["DescribeSnapshots"] = Field(default="DescribeSnapshots", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned from a previous paginated request. Pagination continues from the end of the items returned by
    the previous request."""

    owner_ids: Optional[list[str]] = Field(default=UNSET, alias="OwnerIds")
    """Scopes the results to snapshots with the specified owners. You can specify a combination of Amazon Web Services
    account IDs, self, and amazon."""

    restorable_by_user_ids: Optional[list[str]] = Field(default=UNSET, alias="RestorableByUserIds")
    """The IDs of the Amazon Web Services accounts that can create volumes from the snapshot."""

    snapshot_ids: Optional[list[str]] = Field(default=UNSET, alias="SnapshotIds")
    """The snapshot IDs. Default: Describes the snapshots for which you have create volume permissions."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. description - A description of the snapshot. encrypted - Indicates whether the snapshot is encrypted
    (true | false) owner-alias - The owner alias, from an Amazon-maintained list (amazon). This is not the
    user-configured Amazon Web Services account alias set using the IAM console. We recommend that you use the related
    parameter instead of this filter. owner-id - The Amazon Web Services account ID of the owner. We recommend that you
    use the related parameter instead of this filter. progress - The progress of the snapshot, as a percentage (for
    example, 80%). snapshot-id - The snapsho"""


class ActionDescribeSnapshotsRequestDict(TypedDict):
    action: Literal["DescribeSnapshots"]
    version: Literal["2016-11-15"]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    owner_ids: NotRequired[list[str]]
    restorable_by_user_ids: NotRequired[list[str]]
    snapshot_ids: NotRequired[list[str]]
    dry_run: NotRequired[bool]
    filters: NotRequired[list[FilterDict]]
