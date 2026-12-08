from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EgressOnlyInternetGatewayEnable(str, Enum):
    """Specifies whether to exclude egress-only internet gateway resource from account-level encryption enforcement."""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


EgressOnlyInternetGatewayEnableOrStr: TypeAlias = Annotated[
    EgressOnlyInternetGatewayEnable | str, open_enum_validator(EgressOnlyInternetGatewayEnable)
]
