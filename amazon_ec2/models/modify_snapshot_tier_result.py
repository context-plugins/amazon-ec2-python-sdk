from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ModifySnapshotTierResult(SdkBaseModel):
    snapshot_id: Optional[str] = Field(default=UNSET, alias="SnapshotId")
    """The ID of the snapshot."""

    tiering_start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="TieringStartTime")
    """The date and time when the archive process was started."""


class ModifySnapshotTierResultDict(TypedDict):
    snapshot_id: NotRequired[str]
    tiering_start_time: NotRequired[RFC3339DateTime]
