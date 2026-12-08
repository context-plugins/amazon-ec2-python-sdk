from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAssociating(str, Enum):
    """The state of the association."""

    ASSOCIATING = "associating"
    ASSOCIATED = "associated"
    DISASSOCIATING = "disassociating"
    DISASSOCIATED = "disassociated"

    __str__ = str.__str__


StateAssociatingOrStr: TypeAlias = Annotated[StateAssociating | str, open_enum_validator(StateAssociating)]
