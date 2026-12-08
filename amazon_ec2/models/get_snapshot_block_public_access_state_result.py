from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.managed_by_get_snapshot_block_public_access_state_result import (
    ManagedByGetSnapshotBlockPublicAccessStateResultOrStr,
)
from .enums.state_get_snapshot_block_public_access_state_result import StateGetSnapshotBlockPublicAccessStateResultOrStr


class GetSnapshotBlockPublicAccessStateResult(SdkBaseModel):
    state: Optional[StateGetSnapshotBlockPublicAccessStateResultOrStr] = Field(default=UNSET, alias="State")
    """The current state of block public access for snapshots. Possible values include: block-all-sharing - All public
    sharing of snapshots is blocked. Users in the account can't request new public sharing. Additionally, snapshots that
    were already publicly shared are treated as private and are not publicly available. block-new-sharing - Only new
    public sharing of snapshots is blocked. Users in the account can't request new public sharing. However, snapshots
    that were already publicly shared, remain publicly available. unblocked - Public sharing is not blocked. Users can
    publicly share snapshots."""

    managed_by: Optional[ManagedByGetSnapshotBlockPublicAccessStateResultOrStr] = Field(
        default=UNSET, alias="ManagedBy"
    )
    """The entity that manages the state for block public access for snapshots. Possible values include: account - The
    state is managed by the account. declarative-policy - The state is managed by a declarative policy and can't be
    modified by the account."""


class GetSnapshotBlockPublicAccessStateResultDict(TypedDict):
    state: NotRequired[StateGetSnapshotBlockPublicAccessStateResultOrStr]
    managed_by: NotRequired[ManagedByGetSnapshotBlockPublicAccessStateResultOrStr]
