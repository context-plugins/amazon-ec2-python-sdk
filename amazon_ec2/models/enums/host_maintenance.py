from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HostMaintenance(str, Enum):
    """Indicates whether to enable or disable host maintenance for the Dedicated Host. For more information, see Host
    maintenance in the Amazon EC2 User Guide."""

    ON = "on"
    OFF = "off"

    __str__ = str.__str__


HostMaintenanceOrStr: TypeAlias = Annotated[HostMaintenance | str, open_enum_validator(HostMaintenance)]
