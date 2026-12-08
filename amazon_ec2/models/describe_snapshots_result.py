from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .snapshot import Snapshot, SnapshotDict


class DescribeSnapshotsResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""

    snapshots: Optional[list[Snapshot]] = Field(default=UNSET, alias="Snapshots")
    """Information about the snapshots."""


class DescribeSnapshotsResultDict(TypedDict):
    next_token: NotRequired[str]
    snapshots: NotRequired[list[SnapshotDict]]
