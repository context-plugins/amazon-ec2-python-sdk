from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConnectivityTypeNatGateway(str, Enum):
    """Indicates whether the NAT gateway supports public or private connectivity."""

    PRIVATE = "private"
    PUBLIC = "public"

    __str__ = str.__str__


ConnectivityTypeNatGatewayOrStr: TypeAlias = Annotated[
    ConnectivityTypeNatGateway | str, open_enum_validator(ConnectivityTypeNatGateway)
]
