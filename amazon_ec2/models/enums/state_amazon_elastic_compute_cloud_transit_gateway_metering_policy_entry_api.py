from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonElasticComputeCloudTransitGatewayMeteringPolicyEntryApi(str, Enum):
    """The state of the metering policy entry."""

    AVAILABLE = "available"
    DELETED = "deleted"

    __str__ = str.__str__


StateAmazonElasticComputeCloudTransitGatewayMeteringPolicyEntryApiOrStr: TypeAlias = Annotated[
    StateAmazonElasticComputeCloudTransitGatewayMeteringPolicyEntryApi | str,
    open_enum_validator(StateAmazonElasticComputeCloudTransitGatewayMeteringPolicyEntryApi),
]
