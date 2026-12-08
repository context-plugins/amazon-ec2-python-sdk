from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonElasticComputeCloudPlacementGroupApi(str, Enum):
    """The state of the placement group."""

    PENDING = "pending"
    AVAILABLE = "available"
    DELETING = "deleting"
    DELETED = "deleted"

    __str__ = str.__str__


StateAmazonElasticComputeCloudPlacementGroupApiOrStr: TypeAlias = Annotated[
    StateAmazonElasticComputeCloudPlacementGroupApi | str,
    open_enum_validator(StateAmazonElasticComputeCloudPlacementGroupApi),
]
