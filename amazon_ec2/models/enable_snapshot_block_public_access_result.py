from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_enable_snapshot_block_public_access_result import StateEnableSnapshotBlockPublicAccessResultOrStr


class EnableSnapshotBlockPublicAccessResult(SdkBaseModel):
    state: Optional[StateEnableSnapshotBlockPublicAccessResultOrStr] = Field(default=UNSET, alias="State")
    """The state of block public access for snapshots for the account and Region. Returns either block-all-sharing or
    block-new-sharing if the request succeeds."""


class EnableSnapshotBlockPublicAccessResultDict(TypedDict):
    state: NotRequired[StateEnableSnapshotBlockPublicAccessResultOrStr]
