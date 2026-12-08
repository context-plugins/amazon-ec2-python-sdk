from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EgressOnlyInternetGatewayExclusion(str, Enum):
    """Specifies whether to exclude egress-only internet gateway traffic from encryption enforcement."""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


EgressOnlyInternetGatewayExclusionOrStr: TypeAlias = Annotated[
    EgressOnlyInternetGatewayExclusion | str, open_enum_validator(EgressOnlyInternetGatewayExclusion)
]
