from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonElasticComputeCloudTransitGatewayConnectPeerApi(str, Enum):
    """The state of the Connect peer."""

    PENDING = "pending"
    AVAILABLE = "available"
    DELETING = "deleting"
    DELETED = "deleted"

    __str__ = str.__str__


StateAmazonElasticComputeCloudTransitGatewayConnectPeerApiOrStr: TypeAlias = Annotated[
    StateAmazonElasticComputeCloudTransitGatewayConnectPeerApi | str,
    open_enum_validator(StateAmazonElasticComputeCloudTransitGatewayConnectPeerApi),
]
