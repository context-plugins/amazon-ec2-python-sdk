from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateVpcCidrBlockState(str, Enum):
    """The state of the CIDR block."""

    ASSOCIATING = "associating"
    ASSOCIATED = "associated"
    DISASSOCIATING = "disassociating"
    DISASSOCIATED = "disassociated"
    FAILING = "failing"
    FAILED = "failed"

    __str__ = str.__str__


StateVpcCidrBlockStateOrStr: TypeAlias = Annotated[
    StateVpcCidrBlockState | str, open_enum_validator(StateVpcCidrBlockState)
]
