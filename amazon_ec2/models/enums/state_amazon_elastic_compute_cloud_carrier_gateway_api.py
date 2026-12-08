from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonElasticComputeCloudCarrierGatewayApi(str, Enum):
    """The state of the carrier gateway."""

    PENDING = "pending"
    AVAILABLE = "available"
    DELETING = "deleting"
    DELETED = "deleted"

    __str__ = str.__str__


StateAmazonElasticComputeCloudCarrierGatewayApiOrStr: TypeAlias = Annotated[
    StateAmazonElasticComputeCloudCarrierGatewayApi | str,
    open_enum_validator(StateAmazonElasticComputeCloudCarrierGatewayApi),
]
