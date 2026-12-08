from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeFastSnapshotRestoresRequest(SdkBaseModel):
    action: Literal["DescribeFastSnapshotRestores"] = Field(default="DescribeFastSnapshotRestores", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. The possible values are: availability-zone: The Availability Zone of the snapshot. For example,
    us-east-2a. availability-zone-id: The ID of the Availability Zone of the snapshot. For example, use2-az1. owner-id:
    The ID of the Amazon Web Services account that enabled fast snapshot restore on the snapshot. snapshot-id: The ID of
    the snapshot. state: The state of fast snapshot restores for the snapshot (enabling | optimizing | enabled |
    disabling | disabled)."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned from a previous paginated request. Pagination continues from the end of the items returned by
    the previous request."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDescribeFastSnapshotRestoresRequestDict(TypedDict):
    action: Literal["DescribeFastSnapshotRestores"]
    version: Literal["2016-11-15"]
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    dry_run: NotRequired[bool]
