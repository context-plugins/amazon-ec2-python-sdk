from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateSecondaryNetworkIpv4CidrBlockAssociation(str, Enum):
    """The state of the CIDR block association."""

    ASSOCIATING = "associating"
    ASSOCIATED = "associated"
    ASSOCIATION_FAILED = "association-failed"
    DISASSOCIATING = "disassociating"
    DISASSOCIATED = "disassociated"
    DISASSOCIATION_FAILED = "disassociation-failed"

    __str__ = str.__str__


StateSecondaryNetworkIpv4CidrBlockAssociationOrStr: TypeAlias = Annotated[
    StateSecondaryNetworkIpv4CidrBlockAssociation | str,
    open_enum_validator(StateSecondaryNetworkIpv4CidrBlockAssociation),
]
