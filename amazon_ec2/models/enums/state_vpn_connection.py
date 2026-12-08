from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateVpnConnection(str, Enum):
    """The current state of the VPN connection."""

    PENDING = "pending"
    AVAILABLE = "available"
    DELETING = "deleting"
    DELETED = "deleted"

    __str__ = str.__str__


StateVpnConnectionOrStr: TypeAlias = Annotated[StateVpnConnection | str, open_enum_validator(StateVpnConnection)]
