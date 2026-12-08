from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VpcEndpointState(str, Enum):
    """The state of the VPC endpoint."""

    PENDING_ACCEPTANCE = "PendingAcceptance"
    PENDING = "Pending"
    AVAILABLE = "Available"
    DELETING = "Deleting"
    DELETED = "Deleted"
    REJECTED = "Rejected"
    FAILED = "Failed"
    EXPIRED = "Expired"
    PARTIAL = "Partial"

    __str__ = str.__str__


VpcEndpointStateOrStr: TypeAlias = Annotated[VpcEndpointState | str, open_enum_validator(VpcEndpointState)]
