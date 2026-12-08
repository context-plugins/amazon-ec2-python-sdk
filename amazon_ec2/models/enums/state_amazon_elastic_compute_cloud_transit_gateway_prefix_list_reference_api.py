from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonElasticComputeCloudTransitGatewayPrefixListReferenceApi(str, Enum):
    """The state of the prefix list reference."""

    PENDING = "pending"
    AVAILABLE = "available"
    MODIFYING = "modifying"
    DELETING = "deleting"

    __str__ = str.__str__


StateAmazonElasticComputeCloudTransitGatewayPrefixListReferenceApiOrStr: TypeAlias = Annotated[
    StateAmazonElasticComputeCloudTransitGatewayPrefixListReferenceApi | str,
    open_enum_validator(StateAmazonElasticComputeCloudTransitGatewayPrefixListReferenceApi),
]
