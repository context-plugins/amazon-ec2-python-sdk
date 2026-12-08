from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DefaultRouteTablePropagationModifyTransitGatewayOptions(str, Enum):
    """Indicates whether resource attachments automatically propagate routes to the default propagation route table.
    Enabled by default. If defaultRouteTablePropagation is set to enable, Amazon Web Services Transit Gateway will
    create the default transit gateway route table."""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


DefaultRouteTablePropagationModifyTransitGatewayOptionsOrStr: TypeAlias = Annotated[
    DefaultRouteTablePropagationModifyTransitGatewayOptions | str,
    open_enum_validator(DefaultRouteTablePropagationModifyTransitGatewayOptions),
]
