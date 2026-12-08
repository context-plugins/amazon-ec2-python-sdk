from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NatGatewayEnable(str, Enum):
    """Specifies whether to exclude NAT gateway resource from account-level encryption enforcement."""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


NatGatewayEnableOrStr: TypeAlias = Annotated[NatGatewayEnable | str, open_enum_validator(NatGatewayEnable)]
