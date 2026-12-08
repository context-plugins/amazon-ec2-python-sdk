from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateEnableSnapshotBlockPublicAccessResult(str, Enum):
    """The state of block public access for snapshots for the account and Region. Returns either block-all-sharing or
    block-new-sharing if the request succeeds."""

    BLOCK_ALL_SHARING = "block-all-sharing"
    BLOCK_NEW_SHARING = "block-new-sharing"
    UNBLOCKED = "unblocked"

    __str__ = str.__str__


StateEnableSnapshotBlockPublicAccessResultOrStr: TypeAlias = Annotated[
    StateEnableSnapshotBlockPublicAccessResult | str, open_enum_validator(StateEnableSnapshotBlockPublicAccessResult)
]
