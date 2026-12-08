from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateTransitGatewayPolicyTableAssociation(str, Enum):
    """The state of the transit gateway policy table association."""

    ASSOCIATING = "associating"
    ASSOCIATED = "associated"
    DISASSOCIATING = "disassociating"
    DISASSOCIATED = "disassociated"

    __str__ = str.__str__


StateTransitGatewayPolicyTableAssociationOrStr: TypeAlias = Annotated[
    StateTransitGatewayPolicyTableAssociation | str, open_enum_validator(StateTransitGatewayPolicyTableAssociation)
]
