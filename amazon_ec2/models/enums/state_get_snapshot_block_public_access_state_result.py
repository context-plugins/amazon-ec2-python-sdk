from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateGetSnapshotBlockPublicAccessStateResult(str, Enum):
    """The current state of block public access for snapshots. Possible values include: block-all-sharing - All public
    sharing of snapshots is blocked. Users in the account can't request new public sharing. Additionally, snapshots that
    were already publicly shared are treated as private and are not publicly available. block-new-sharing - Only new
    public sharing of snapshots is blocked. Users in the account can't request new public sharing. However, snapshots
    that were already publicly shared, remain publicly available. unblocked - Public sharing is not blocked. Users can
    publicly share snapshots."""

    BLOCK_ALL_SHARING = "block-all-sharing"
    BLOCK_NEW_SHARING = "block-new-sharing"
    UNBLOCKED = "unblocked"

    __str__ = str.__str__


StateGetSnapshotBlockPublicAccessStateResultOrStr: TypeAlias = Annotated[
    StateGetSnapshotBlockPublicAccessStateResult | str,
    open_enum_validator(StateGetSnapshotBlockPublicAccessStateResult),
]
