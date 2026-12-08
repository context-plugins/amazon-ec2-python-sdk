from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonElasticComputeCloudRouteServerEndpointApi(str, Enum):
    """The current state of the route server endpoint."""

    PENDING = "pending"
    AVAILABLE = "available"
    DELETING = "deleting"
    DELETED = "deleted"
    FAILING = "failing"
    FAILED = "failed"
    DELETE_FAILED = "delete-failed"

    __str__ = str.__str__


StateAmazonElasticComputeCloudRouteServerEndpointApiOrStr: TypeAlias = Annotated[
    StateAmazonElasticComputeCloudRouteServerEndpointApi | str,
    open_enum_validator(StateAmazonElasticComputeCloudRouteServerEndpointApi),
]
