from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VirtualPrivateGatewayEnable(str, Enum):
    """Specifies whether to exclude virtual private gateway resource from account-level encryption enforcement."""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


VirtualPrivateGatewayEnableOrStr: TypeAlias = Annotated[
    VirtualPrivateGatewayEnable | str, open_enum_validator(VirtualPrivateGatewayEnable)
]
