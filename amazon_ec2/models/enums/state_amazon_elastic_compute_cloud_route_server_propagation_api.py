from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonElasticComputeCloudRouteServerPropagationApi(str, Enum):
    """The current state of route propagation."""

    PENDING = "pending"
    AVAILABLE = "available"
    DELETING = "deleting"

    __str__ = str.__str__


StateAmazonElasticComputeCloudRouteServerPropagationApiOrStr: TypeAlias = Annotated[
    StateAmazonElasticComputeCloudRouteServerPropagationApi | str,
    open_enum_validator(StateAmazonElasticComputeCloudRouteServerPropagationApi),
]
