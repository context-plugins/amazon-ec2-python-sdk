from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateMonitoring(str, Enum):
    """Indicates whether detailed monitoring is enabled. Otherwise, basic monitoring is enabled."""

    DISABLED = "disabled"
    DISABLING = "disabling"
    ENABLED = "enabled"
    PENDING = "pending"

    __str__ = str.__str__


StateMonitoringOrStr: TypeAlias = Annotated[StateMonitoring | str, open_enum_validator(StateMonitoring)]
