from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateBlockallsharing(str, Enum):
    """The mode in which to enable block public access for snapshots for the Region. Specify one of the following
    values: block-all-sharing - Prevents all public sharing of snapshots in the Region. Users in the account will no
    longer be able to request new public sharing. Additionally, snapshots that are already publicly shared are treated
    as private and they are no longer publicly available. block-new-sharing - Prevents only new public sharing of
    snapshots in the Region. Users in the account will no longer be able to request new public sharing. However,
    snapshots that are already publicly shared, re"""

    BLOCK_ALL_SHARING = "block-all-sharing"
    BLOCK_NEW_SHARING = "block-new-sharing"
    UNBLOCKED = "unblocked"

    __str__ = str.__str__


StateBlockallsharingOrStr: TypeAlias = Annotated[StateBlockallsharing | str, open_enum_validator(StateBlockallsharing)]
