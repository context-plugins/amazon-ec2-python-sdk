from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonElasticComputeCloudTransitGatewayMulticastDomainApi(str, Enum):
    """The state of the subnet association."""

    PENDING_ACCEPTANCE = "pendingAcceptance"
    ASSOCIATING = "associating"
    ASSOCIATED = "associated"
    DISASSOCIATING = "disassociating"
    DISASSOCIATED = "disassociated"
    REJECTED = "rejected"
    FAILED = "failed"

    __str__ = str.__str__


StateAmazonElasticComputeCloudTransitGatewayMulticastDomainApiOrStr: TypeAlias = Annotated[
    StateAmazonElasticComputeCloudTransitGatewayMulticastDomainApi | str,
    open_enum_validator(StateAmazonElasticComputeCloudTransitGatewayMulticastDomainApi),
]
