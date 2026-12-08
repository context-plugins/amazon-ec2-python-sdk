from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DnsSupportModifyTransitGatewayOptions(str, Enum):
    """Enable or disable DNS support."""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


DnsSupportModifyTransitGatewayOptionsOrStr: TypeAlias = Annotated[
    DnsSupportModifyTransitGatewayOptions | str, open_enum_validator(DnsSupportModifyTransitGatewayOptions)
]
