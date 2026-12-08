from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateDisableSnapshotBlockPublicAccessResult(str, Enum):
    """Returns unblocked if the request succeeds."""

    BLOCK_ALL_SHARING = "block-all-sharing"
    BLOCK_NEW_SHARING = "block-new-sharing"
    UNBLOCKED = "unblocked"

    __str__ = str.__str__


StateDisableSnapshotBlockPublicAccessResultOrStr: TypeAlias = Annotated[
    StateDisableSnapshotBlockPublicAccessResult | str, open_enum_validator(StateDisableSnapshotBlockPublicAccessResult)
]
