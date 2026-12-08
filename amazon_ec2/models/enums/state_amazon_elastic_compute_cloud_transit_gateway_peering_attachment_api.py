from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonElasticComputeCloudTransitGatewayPeeringAttachmentApi(str, Enum):
    """The state of the transit gateway peering attachment. Note that the initiating state has been deprecated."""

    INITIATING = "initiating"
    INITIATING_REQUEST = "initiatingRequest"
    PENDING_ACCEPTANCE = "pendingAcceptance"
    ROLLING_BACK = "rollingBack"
    PENDING = "pending"
    AVAILABLE = "available"
    MODIFYING = "modifying"
    DELETING = "deleting"
    DELETED = "deleted"
    FAILED = "failed"
    REJECTED = "rejected"
    REJECTING = "rejecting"
    FAILING = "failing"

    __str__ = str.__str__


StateAmazonElasticComputeCloudTransitGatewayPeeringAttachmentApiOrStr: TypeAlias = Annotated[
    StateAmazonElasticComputeCloudTransitGatewayPeeringAttachmentApi | str,
    open_enum_validator(StateAmazonElasticComputeCloudTransitGatewayPeeringAttachmentApi),
]
