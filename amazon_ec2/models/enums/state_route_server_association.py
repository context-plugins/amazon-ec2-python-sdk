from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateRouteServerAssociation(str, Enum):
    """The current state of the association."""

    ASSOCIATING = "associating"
    ASSOCIATED = "associated"
    DISASSOCIATING = "disassociating"

    __str__ = str.__str__


StateRouteServerAssociationOrStr: TypeAlias = Annotated[
    StateRouteServerAssociation | str, open_enum_validator(StateRouteServerAssociation)
]
