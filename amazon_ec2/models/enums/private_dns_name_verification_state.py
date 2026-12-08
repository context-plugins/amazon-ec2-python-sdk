from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PrivateDnsNameVerificationState(str, Enum):
    """The verification state of the VPC endpoint service. Consumers of the endpoint service cannot use the private name
    when the state is not verified."""

    PENDING_VERIFICATION = "pendingVerification"
    VERIFIED = "verified"
    FAILED = "failed"

    __str__ = str.__str__


PrivateDnsNameVerificationStateOrStr: TypeAlias = Annotated[
    PrivateDnsNameVerificationState | str, open_enum_validator(PrivateDnsNameVerificationState)
]
