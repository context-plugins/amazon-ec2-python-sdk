from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonElasticComputeCloudSecondaryNetworkApi(str, Enum):
    """The state of the secondary network."""

    CREATE_IN_PROGRESS = "create-in-progress"
    CREATE_COMPLETE = "create-complete"
    CREATE_FAILED = "create-failed"
    DELETE_IN_PROGRESS = "delete-in-progress"
    DELETE_COMPLETE = "delete-complete"
    DELETE_FAILED = "delete-failed"

    __str__ = str.__str__


StateAmazonElasticComputeCloudSecondaryNetworkApiOrStr: TypeAlias = Annotated[
    StateAmazonElasticComputeCloudSecondaryNetworkApi | str,
    open_enum_validator(StateAmazonElasticComputeCloudSecondaryNetworkApi),
]
