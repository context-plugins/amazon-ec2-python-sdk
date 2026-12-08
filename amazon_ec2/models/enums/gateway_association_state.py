from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GatewayAssociationState(str, Enum):
    """The current state of the gateway association."""

    ASSOCIATED = "associated"
    NOT_ASSOCIATED = "not-associated"
    ASSOCIATING = "associating"
    DISASSOCIATING = "disassociating"

    __str__ = str.__str__


GatewayAssociationStateOrStr: TypeAlias = Annotated[
    GatewayAssociationState | str, open_enum_validator(GatewayAssociationState)
]
