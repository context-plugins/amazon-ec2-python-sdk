from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InternetGatewayEnable(str, Enum):
    """Specifies whether to exclude internet gateway resource from account-level encryption enforcement."""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


InternetGatewayEnableOrStr: TypeAlias = Annotated[
    InternetGatewayEnable | str, open_enum_validator(InternetGatewayEnable)
]
