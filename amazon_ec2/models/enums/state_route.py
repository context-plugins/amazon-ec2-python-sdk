from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateRoute(str, Enum):
    """The state of the route. The blackhole state indicates that the route's target isn't available (for example, the
    specified gateway isn't attached to the VPC, or the specified NAT instance has been terminated)."""

    ACTIVE = "active"
    BLACKHOLE = "blackhole"
    FILTERED = "filtered"

    __str__ = str.__str__


StateRouteOrStr: TypeAlias = Annotated[StateRoute | str, open_enum_validator(StateRoute)]
