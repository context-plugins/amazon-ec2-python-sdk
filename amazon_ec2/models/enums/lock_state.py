from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LockState(str, Enum):
    """The state of the snapshot lock. Valid states include: compliance-cooloff - The snapshot has been locked in
    compliance mode but it is still within the cooling-off period. The snapshot can't be deleted, but it can be unlocked
    and the lock settings can be modified by users with appropriate permissions. governance - The snapshot is locked in
    governance mode. The snapshot can't be deleted, but it can be unlocked and the lock settings can be modified by
    users with appropriate permissions. compliance - The snapshot is locked in compliance mode and the cooling-off
    period has expired. The snapshot can'"""

    COMPLIANCE = "compliance"
    GOVERNANCE = "governance"
    COMPLIANCE_COOLOFF = "compliance-cooloff"
    EXPIRED = "expired"

    __str__ = str.__str__


LockStateOrStr: TypeAlias = Annotated[LockState | str, open_enum_validator(LockState)]
