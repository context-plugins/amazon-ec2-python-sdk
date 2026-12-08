from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonElasticComputeCloudRouteServerPeerApi(str, Enum):
    """The operational status of the BGP session. The status enables you to monitor session liveness if you lack
    monitoring on your router/appliance."""

    UP = "up"
    DOWN = "down"

    __str__ = str.__str__


StatusAmazonElasticComputeCloudRouteServerPeerApiOrStr: TypeAlias = Annotated[
    StatusAmazonElasticComputeCloudRouteServerPeerApi | str,
    open_enum_validator(StatusAmazonElasticComputeCloudRouteServerPeerApi),
]
