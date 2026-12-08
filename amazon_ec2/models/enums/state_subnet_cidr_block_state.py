from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateSubnetCidrBlockState(str, Enum):
    """The state of a CIDR block."""

    ASSOCIATING = "associating"
    ASSOCIATED = "associated"
    DISASSOCIATING = "disassociating"
    DISASSOCIATED = "disassociated"
    FAILING = "failing"
    FAILED = "failed"

    __str__ = str.__str__


StateSubnetCidrBlockStateOrStr: TypeAlias = Annotated[
    StateSubnetCidrBlockState | str, open_enum_validator(StateSubnetCidrBlockState)
]
