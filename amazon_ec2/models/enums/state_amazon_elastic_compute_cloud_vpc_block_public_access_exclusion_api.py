from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonElasticComputeCloudVpcBlockPublicAccessExclusionApi(str, Enum):
    """The state of the exclusion."""

    CREATE_IN_PROGRESS = "create-in-progress"
    CREATE_COMPLETE = "create-complete"
    CREATE_FAILED = "create-failed"
    UPDATE_IN_PROGRESS = "update-in-progress"
    UPDATE_COMPLETE = "update-complete"
    UPDATE_FAILED = "update-failed"
    DELETE_IN_PROGRESS = "delete-in-progress"
    DELETE_COMPLETE = "delete-complete"
    DISABLE_IN_PROGRESS = "disable-in-progress"
    DISABLE_COMPLETE = "disable-complete"

    __str__ = str.__str__


StateAmazonElasticComputeCloudVpcBlockPublicAccessExclusionApiOrStr: TypeAlias = Annotated[
    StateAmazonElasticComputeCloudVpcBlockPublicAccessExclusionApi | str,
    open_enum_validator(StateAmazonElasticComputeCloudVpcBlockPublicAccessExclusionApi),
]
