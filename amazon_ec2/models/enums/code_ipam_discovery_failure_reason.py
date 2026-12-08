from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CodeIpamDiscoveryFailureReason(str, Enum):
    """The discovery failure code. assume-role-failure - IPAM could not assume the Amazon Web Services IAM
    service-linked role. This could be because of any of the following: SLR has not been created yet and IPAM is still
    creating it. You have opted-out of the IPAM home Region. Account you are using as your IPAM account has been
    suspended. throttling-failure - IPAM account is already using the allotted transactions per second and IPAM is
    receiving a throttling error when assuming the Amazon Web Services IAM SLR. unauthorized-failure - Amazon Web
    Services account making the request is not authorized."""

    ASSUME_ROLE_FAILURE = "assume-role-failure"
    THROTTLING_FAILURE = "throttling-failure"
    UNAUTHORIZED_FAILURE = "unauthorized-failure"

    __str__ = str.__str__


CodeIpamDiscoveryFailureReasonOrStr: TypeAlias = Annotated[
    CodeIpamDiscoveryFailureReason | str, open_enum_validator(CodeIpamDiscoveryFailureReason)
]
