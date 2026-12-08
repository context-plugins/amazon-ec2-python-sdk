from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HostRecoveryHost(str, Enum):
    """Indicates whether host recovery is enabled or disabled for the Dedicated Host."""

    ON = "on"
    OFF = "off"

    __str__ = str.__str__


HostRecoveryHostOrStr: TypeAlias = Annotated[HostRecoveryHost | str, open_enum_validator(HostRecoveryHost)]
