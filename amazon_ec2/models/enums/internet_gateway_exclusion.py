from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InternetGatewayExclusion(str, Enum):
    """Specifies whether to exclude internet gateway traffic from encryption enforcement."""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


InternetGatewayExclusionOrStr: TypeAlias = Annotated[
    InternetGatewayExclusion | str, open_enum_validator(InternetGatewayExclusion)
]
