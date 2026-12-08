from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonElasticComputeCloudRouteServerPeerApi(str, Enum):
    """The current state of the route server peer."""

    PENDING = "pending"
    AVAILABLE = "available"
    DELETING = "deleting"
    DELETED = "deleted"
    FAILING = "failing"
    FAILED = "failed"

    __str__ = str.__str__


StateAmazonElasticComputeCloudRouteServerPeerApiOrStr: TypeAlias = Annotated[
    StateAmazonElasticComputeCloudRouteServerPeerApi | str,
    open_enum_validator(StateAmazonElasticComputeCloudRouteServerPeerApi),
]
