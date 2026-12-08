from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonElasticComputeCloudTransitGatewayClientVpnAttachmentApi(str, Enum):
    """The state of the Transit Gateway attachment."""

    PENDING_ACCEPTANCE = "pending-acceptance"
    PENDING = "pending"
    REJECTED = "rejected"
    AVAILABLE = "available"
    DELETING = "deleting"
    DELETED = "deleted"

    __str__ = str.__str__


StateAmazonElasticComputeCloudTransitGatewayClientVpnAttachmentApiOrStr: TypeAlias = Annotated[
    StateAmazonElasticComputeCloudTransitGatewayClientVpnAttachmentApi | str,
    open_enum_validator(StateAmazonElasticComputeCloudTransitGatewayClientVpnAttachmentApi),
]
