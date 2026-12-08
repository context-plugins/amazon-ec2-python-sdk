from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .describe_fast_snapshot_restore_success_item import (
    DescribeFastSnapshotRestoreSuccessItem,
    DescribeFastSnapshotRestoreSuccessItemDict,
)


class DescribeFastSnapshotRestoresResult(SdkBaseModel):
    fast_snapshot_restores: Optional[list[DescribeFastSnapshotRestoreSuccessItem]] = Field(
        default=UNSET, alias="FastSnapshotRestores"
    )
    """Information about the state of fast snapshot restores."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""


class DescribeFastSnapshotRestoresResultDict(TypedDict):
    fast_snapshot_restores: NotRequired[list[DescribeFastSnapshotRestoreSuccessItemDict]]
    next_token: NotRequired[str]
