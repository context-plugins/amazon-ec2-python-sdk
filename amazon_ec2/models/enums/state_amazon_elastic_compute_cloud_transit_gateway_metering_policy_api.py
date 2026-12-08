from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonElasticComputeCloudTransitGatewayMeteringPolicyApi(str, Enum):
    """The state of the transit gateway metering policy."""

    AVAILABLE = "available"
    DELETED = "deleted"
    PENDING = "pending"
    MODIFYING = "modifying"
    DELETING = "deleting"

    __str__ = str.__str__


StateAmazonElasticComputeCloudTransitGatewayMeteringPolicyApiOrStr: TypeAlias = Annotated[
    StateAmazonElasticComputeCloudTransitGatewayMeteringPolicyApi | str,
    open_enum_validator(StateAmazonElasticComputeCloudTransitGatewayMeteringPolicyApi),
]
