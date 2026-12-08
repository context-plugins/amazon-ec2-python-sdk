from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .locked_snapshots_info import LockedSnapshotsInfo, LockedSnapshotsInfoDict


class DescribeLockedSnapshotsResult(SdkBaseModel):
    snapshots: Optional[list[LockedSnapshotsInfo]] = Field(default=UNSET, alias="Snapshots")
    """Information about the snapshots."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""


class DescribeLockedSnapshotsResultDict(TypedDict):
    snapshots: NotRequired[list[LockedSnapshotsInfoDict]]
    next_token: NotRequired[str]
