from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LambdaEnable(str, Enum):
    """Specifies whether to exclude Lambda service from account-level encryption enforcement."""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


LambdaEnableOrStr: TypeAlias = Annotated[LambdaEnable | str, open_enum_validator(LambdaEnable)]
