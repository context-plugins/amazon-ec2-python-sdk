from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LaunchStatus(str, Enum):
    """Only supported for UltraServers. Indicates whether you can launch instances into the Capacity Reservation. A
    Capacity Reservation can have the following launch statuses: launchable - You can launch instances into the Capacity
    Reservation. unlaunchable - You can't launch instances into the Capacity Reservation. For example, the Capacity
    Reservation is not active."""

    LAUNCHABLE = "launchable"
    UNLAUNCHABLE = "unlaunchable"

    __str__ = str.__str__


LaunchStatusOrStr: TypeAlias = Annotated[LaunchStatus | str, open_enum_validator(LaunchStatus)]
