from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateSecurityGroupVpcAssociation(str, Enum):
    """The association's state."""

    ASSOCIATING = "associating"
    ASSOCIATED = "associated"
    ASSOCIATION_FAILED = "association-failed"
    DISASSOCIATING = "disassociating"
    DISASSOCIATED = "disassociated"
    DISASSOCIATION_FAILED = "disassociation-failed"

    __str__ = str.__str__


StateSecurityGroupVpcAssociationOrStr: TypeAlias = Annotated[
    StateSecurityGroupVpcAssociation | str, open_enum_validator(StateSecurityGroupVpcAssociation)
]
