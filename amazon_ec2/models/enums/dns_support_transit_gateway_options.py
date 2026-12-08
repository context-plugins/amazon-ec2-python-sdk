from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DnsSupportTransitGatewayOptions(str, Enum):
    """Indicates whether DNS support is enabled."""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


DnsSupportTransitGatewayOptionsOrStr: TypeAlias = Annotated[
    DnsSupportTransitGatewayOptions | str, open_enum_validator(DnsSupportTransitGatewayOptions)
]
