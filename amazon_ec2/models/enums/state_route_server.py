from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateRouteServer(str, Enum):
    """The current state of the route server."""

    PENDING = "pending"
    AVAILABLE = "available"
    MODIFYING = "modifying"
    DELETING = "deleting"
    DELETED = "deleted"

    __str__ = str.__str__


StateRouteServerOrStr: TypeAlias = Annotated[StateRouteServer | str, open_enum_validator(StateRouteServer)]
