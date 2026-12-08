from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAssociateSecurityGroupVpcResult(str, Enum):
    """The state of the association."""

    ASSOCIATING = "associating"
    ASSOCIATED = "associated"
    ASSOCIATION_FAILED = "association-failed"
    DISASSOCIATING = "disassociating"
    DISASSOCIATED = "disassociated"
    DISASSOCIATION_FAILED = "disassociation-failed"

    __str__ = str.__str__


StateAssociateSecurityGroupVpcResultOrStr: TypeAlias = Annotated[
    StateAssociateSecurityGroupVpcResult | str, open_enum_validator(StateAssociateSecurityGroupVpcResult)
]
