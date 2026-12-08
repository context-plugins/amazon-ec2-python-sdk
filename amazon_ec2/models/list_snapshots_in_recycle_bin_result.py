from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .snapshot_recycle_bin_info import SnapshotRecycleBinInfo, SnapshotRecycleBinInfoDict


class ListSnapshotsInRecycleBinResult(SdkBaseModel):
    snapshots: Optional[list[SnapshotRecycleBinInfo]] = Field(default=UNSET, alias="Snapshots")
    """Information about the snapshots."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""


class ListSnapshotsInRecycleBinResultDict(TypedDict):
    snapshots: NotRequired[list[SnapshotRecycleBinInfoDict]]
    next_token: NotRequired[str]
