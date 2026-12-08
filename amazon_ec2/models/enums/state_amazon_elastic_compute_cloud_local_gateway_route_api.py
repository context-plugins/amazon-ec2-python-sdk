from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonElasticComputeCloudLocalGatewayRouteApi(str, Enum):
    """The state of the route."""

    PENDING = "pending"
    ACTIVE = "active"
    BLACKHOLE = "blackhole"
    DELETING = "deleting"
    DELETED = "deleted"

    __str__ = str.__str__


StateAmazonElasticComputeCloudLocalGatewayRouteApiOrStr: TypeAlias = Annotated[
    StateAmazonElasticComputeCloudLocalGatewayRouteApi | str,
    open_enum_validator(StateAmazonElasticComputeCloudLocalGatewayRouteApi),
]
