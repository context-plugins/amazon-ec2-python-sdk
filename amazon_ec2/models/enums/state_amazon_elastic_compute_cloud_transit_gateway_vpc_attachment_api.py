from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonElasticComputeCloudTransitGatewayVpcAttachmentApi(str, Enum):
    """The state of the VPC attachment. Note that the initiating state has been deprecated."""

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


StateAmazonElasticComputeCloudTransitGatewayVpcAttachmentApiOrStr: TypeAlias = Annotated[
    StateAmazonElasticComputeCloudTransitGatewayVpcAttachmentApi | str,
    open_enum_validator(StateAmazonElasticComputeCloudTransitGatewayVpcAttachmentApi),
]
