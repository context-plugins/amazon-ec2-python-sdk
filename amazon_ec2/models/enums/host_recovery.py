from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HostRecovery(str, Enum):
    """Indicates whether to enable or disable host recovery for the Dedicated Host. Host recovery is disabled by
    default. For more information, see Host recovery in the Amazon EC2 User Guide. Default: off"""

    ON = "on"
    OFF = "off"

    __str__ = str.__str__


HostRecoveryOrStr: TypeAlias = Annotated[HostRecovery | str, open_enum_validator(HostRecovery)]
