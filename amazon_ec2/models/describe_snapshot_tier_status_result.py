from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .snapshot_tier_status import SnapshotTierStatus, SnapshotTierStatusDict


class DescribeSnapshotTierStatusResult(SdkBaseModel):
    snapshot_tier_statuses: Optional[list[SnapshotTierStatus]] = Field(default=UNSET, alias="SnapshotTierStatuses")
    """Information about the snapshot's storage tier."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""


class DescribeSnapshotTierStatusResultDict(TypedDict):
    snapshot_tier_statuses: NotRequired[list[SnapshotTierStatusDict]]
    next_token: NotRequired[str]
