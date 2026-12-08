from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LockMode(str, Enum):
    """The mode in which to lock the snapshot. Specify one of the following: governance - Locks the snapshot in
    governance mode. Snapshots locked in governance mode can't be deleted until one of the following conditions are met:
    The lock duration expires. The snapshot is unlocked by a user with the appropriate permissions. Users with the
    appropriate IAM permissions can unlock the snapshot, increase or decrease the lock duration, and change the lock
    mode to compliance at any time. If you lock a snapshot in governance mode, omit CoolOffPeriod. compliance - Locks
    the snapshot in compliance mode. Snapsho"""

    COMPLIANCE = "compliance"
    GOVERNANCE = "governance"

    __str__ = str.__str__


LockModeOrStr: TypeAlias = Annotated[LockMode | str, open_enum_validator(LockMode)]
