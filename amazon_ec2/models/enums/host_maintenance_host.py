from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HostMaintenanceHost(str, Enum):
    """Indicates whether host maintenance is enabled or disabled for the Dedicated Host."""

    ON = "on"
    OFF = "off"

    __str__ = str.__str__


HostMaintenanceHostOrStr: TypeAlias = Annotated[HostMaintenanceHost | str, open_enum_validator(HostMaintenanceHost)]
