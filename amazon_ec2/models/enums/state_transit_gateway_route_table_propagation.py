from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateTransitGatewayRouteTablePropagation(str, Enum):
    """The state of the resource."""

    ENABLING = "enabling"
    ENABLED = "enabled"
    DISABLING = "disabling"
    DISABLED = "disabled"

    __str__ = str.__str__


StateTransitGatewayRouteTablePropagationOrStr: TypeAlias = Annotated[
    StateTransitGatewayRouteTablePropagation | str, open_enum_validator(StateTransitGatewayRouteTablePropagation)
]
