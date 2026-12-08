from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonElasticComputeCloudTransitGatewayConnectApi(str, Enum):
    """The state of the attachment."""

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


StateAmazonElasticComputeCloudTransitGatewayConnectApiOrStr: TypeAlias = Annotated[
    StateAmazonElasticComputeCloudTransitGatewayConnectApi | str,
    open_enum_validator(StateAmazonElasticComputeCloudTransitGatewayConnectApi),
]
