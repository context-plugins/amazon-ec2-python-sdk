from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DefaultRouteTableAssociationTransitGatewayOptions(str, Enum):
    """Indicates whether resource attachments are automatically associated with the default association route table.
    Enabled by default. Either defaultRouteTableAssociation or defaultRouteTablePropagation must be set to enable for
    Amazon Web Services Transit Gateway to create the default transit gateway route table."""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


DefaultRouteTableAssociationTransitGatewayOptionsOrStr: TypeAlias = Annotated[
    DefaultRouteTableAssociationTransitGatewayOptions | str,
    open_enum_validator(DefaultRouteTableAssociationTransitGatewayOptions),
]
