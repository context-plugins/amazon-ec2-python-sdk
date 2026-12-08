from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateRouteTableAssociationState(str, Enum):
    """The state of the association."""

    ASSOCIATING = "associating"
    ASSOCIATED = "associated"
    DISASSOCIATING = "disassociating"
    DISASSOCIATED = "disassociated"
    FAILED = "failed"

    __str__ = str.__str__


StateRouteTableAssociationStateOrStr: TypeAlias = Annotated[
    StateRouteTableAssociationState | str, open_enum_validator(StateRouteTableAssociationState)
]
