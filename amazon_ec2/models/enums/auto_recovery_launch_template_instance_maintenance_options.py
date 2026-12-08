from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AutoRecoveryLaunchTemplateInstanceMaintenanceOptions(str, Enum):
    """Disables the automatic recovery behavior of your instance or sets it to default."""

    DEFAULT = "default"
    DISABLED = "disabled"

    __str__ = str.__str__


AutoRecoveryLaunchTemplateInstanceMaintenanceOptionsOrStr: TypeAlias = Annotated[
    AutoRecoveryLaunchTemplateInstanceMaintenanceOptions | str,
    open_enum_validator(AutoRecoveryLaunchTemplateInstanceMaintenanceOptions),
]
