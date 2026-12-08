from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DynamicRouting(str, Enum):
    """Describes whether dynamic routing is enabled or disabled for the transit gateway peering attachment."""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


DynamicRoutingOrStr: TypeAlias = Annotated[DynamicRouting | str, open_enum_validator(DynamicRouting)]
