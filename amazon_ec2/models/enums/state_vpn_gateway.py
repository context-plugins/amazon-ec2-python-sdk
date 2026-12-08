from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateVpnGateway(str, Enum):
    """The current state of the virtual private gateway."""

    PENDING = "pending"
    AVAILABLE = "available"
    DELETING = "deleting"
    DELETED = "deleted"

    __str__ = str.__str__


StateVpnGatewayOrStr: TypeAlias = Annotated[StateVpnGateway | str, open_enum_validator(StateVpnGateway)]
