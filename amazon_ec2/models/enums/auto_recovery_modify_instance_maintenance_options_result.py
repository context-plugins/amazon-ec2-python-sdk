from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AutoRecoveryModifyInstanceMaintenanceOptionsResult(str, Enum):
    """Provides information on the current automatic recovery behavior of your instance."""

    DISABLED = "disabled"
    DEFAULT = "default"

    __str__ = str.__str__


AutoRecoveryModifyInstanceMaintenanceOptionsResultOrStr: TypeAlias = Annotated[
    AutoRecoveryModifyInstanceMaintenanceOptionsResult | str,
    open_enum_validator(AutoRecoveryModifyInstanceMaintenanceOptionsResult),
]
