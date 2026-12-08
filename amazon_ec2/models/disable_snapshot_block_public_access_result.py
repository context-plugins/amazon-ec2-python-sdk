from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_disable_snapshot_block_public_access_result import StateDisableSnapshotBlockPublicAccessResultOrStr


class DisableSnapshotBlockPublicAccessResult(SdkBaseModel):
    state: Optional[StateDisableSnapshotBlockPublicAccessResultOrStr] = Field(default=UNSET, alias="State")
    """Returns unblocked if the request succeeds."""


class DisableSnapshotBlockPublicAccessResultDict(TypedDict):
    state: NotRequired[StateDisableSnapshotBlockPublicAccessResultOrStr]
