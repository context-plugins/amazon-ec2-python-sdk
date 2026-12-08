from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DefaultRouteTableAssociationModifyTransitGatewayOptions(str, Enum):
    """Enable or disable automatic association with the default association route table."""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


DefaultRouteTableAssociationModifyTransitGatewayOptionsOrStr: TypeAlias = Annotated[
    DefaultRouteTableAssociationModifyTransitGatewayOptions | str,
    open_enum_validator(DefaultRouteTableAssociationModifyTransitGatewayOptions),
]
