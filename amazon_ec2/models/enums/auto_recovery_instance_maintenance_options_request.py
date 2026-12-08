from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AutoRecoveryInstanceMaintenanceOptionsRequest(str, Enum):
    """Disables the automatic recovery behavior of your instance or sets it to default. For more information, see
    Simplified automatic recovery."""

    DISABLED = "disabled"
    DEFAULT = "default"

    __str__ = str.__str__


AutoRecoveryInstanceMaintenanceOptionsRequestOrStr: TypeAlias = Annotated[
    AutoRecoveryInstanceMaintenanceOptionsRequest | str,
    open_enum_validator(AutoRecoveryInstanceMaintenanceOptionsRequest),
]
