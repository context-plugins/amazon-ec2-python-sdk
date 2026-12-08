from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeTransitGatewayRoute(str, Enum):
    """The route type."""

    STATIC = "static"
    PROPAGATED = "propagated"
    SYSTEM = "system"

    __str__ = str.__str__


TypeTransitGatewayRouteOrStr: TypeAlias = Annotated[
    TypeTransitGatewayRoute | str, open_enum_validator(TypeTransitGatewayRoute)
]
