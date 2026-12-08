from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateDisassociateSecurityGroupVpcResult(str, Enum):
    """The state of the disassociation."""

    ASSOCIATING = "associating"
    ASSOCIATED = "associated"
    ASSOCIATION_FAILED = "association-failed"
    DISASSOCIATING = "disassociating"
    DISASSOCIATED = "disassociated"
    DISASSOCIATION_FAILED = "disassociation-failed"

    __str__ = str.__str__


StateDisassociateSecurityGroupVpcResultOrStr: TypeAlias = Annotated[
    StateDisassociateSecurityGroupVpcResult | str, open_enum_validator(StateDisassociateSecurityGroupVpcResult)
]
