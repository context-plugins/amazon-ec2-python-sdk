from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonElasticComputeCloudTransitGatewayRouteTablePropagationApi(str, Enum):
    """The state."""

    ENABLING = "enabling"
    ENABLED = "enabled"
    DISABLING = "disabling"
    DISABLED = "disabled"

    __str__ = str.__str__


StateAmazonElasticComputeCloudTransitGatewayRouteTablePropagationApiOrStr: TypeAlias = Annotated[
    StateAmazonElasticComputeCloudTransitGatewayRouteTablePropagationApi | str,
    open_enum_validator(StateAmazonElasticComputeCloudTransitGatewayRouteTablePropagationApi),
]
