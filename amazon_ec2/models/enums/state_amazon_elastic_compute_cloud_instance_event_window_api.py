from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonElasticComputeCloudInstanceEventWindowApi(str, Enum):
    """The current state of the event window."""

    CREATING = "creating"
    DELETING = "deleting"
    ACTIVE = "active"
    DELETED = "deleted"

    __str__ = str.__str__


StateAmazonElasticComputeCloudInstanceEventWindowApiOrStr: TypeAlias = Annotated[
    StateAmazonElasticComputeCloudInstanceEventWindowApi | str,
    open_enum_validator(StateAmazonElasticComputeCloudInstanceEventWindowApi),
]
