from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CodeIpamPoolCidrFailureReason(str, Enum):
    """An error code related to why an IPAM pool CIDR failed to be provisioned."""

    CIDR_NOT_AVAILABLE = "cidr-not-available"
    LIMIT_EXCEEDED = "limit-exceeded"

    __str__ = str.__str__


CodeIpamPoolCidrFailureReasonOrStr: TypeAlias = Annotated[
    CodeIpamPoolCidrFailureReason | str, open_enum_validator(CodeIpamPoolCidrFailureReason)
]
