from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class CopySnapshotResult(SdkBaseModel):
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Any tags applied to the new snapshot."""

    snapshot_id: Optional[str] = Field(default=UNSET, alias="SnapshotId")
    """The ID of the new snapshot."""


class CopySnapshotResultDict(TypedDict):
    tags: NotRequired[list[TagModelDict]]
    snapshot_id: NotRequired[str]
