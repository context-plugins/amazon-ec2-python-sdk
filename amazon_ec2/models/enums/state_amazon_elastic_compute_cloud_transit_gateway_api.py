from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonElasticComputeCloudTransitGatewayApi(str, Enum):
    """The state of the transit gateway."""

    PENDING = "pending"
    AVAILABLE = "available"
    MODIFYING = "modifying"
    DELETING = "deleting"
    DELETED = "deleted"

    __str__ = str.__str__


StateAmazonElasticComputeCloudTransitGatewayApiOrStr: TypeAlias = Annotated[
    StateAmazonElasticComputeCloudTransitGatewayApi | str,
    open_enum_validator(StateAmazonElasticComputeCloudTransitGatewayApi),
]
