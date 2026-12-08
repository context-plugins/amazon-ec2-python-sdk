from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonElasticComputeCloudInstanceConnectEndpointApi(str, Enum):
    """The current state of the EC2 Instance Connect Endpoint."""

    CREATE_IN_PROGRESS = "create-in-progress"
    CREATE_COMPLETE = "create-complete"
    CREATE_FAILED = "create-failed"
    DELETE_IN_PROGRESS = "delete-in-progress"
    DELETE_COMPLETE = "delete-complete"
    DELETE_FAILED = "delete-failed"
    UPDATE_IN_PROGRESS = "update-in-progress"
    UPDATE_COMPLETE = "update-complete"
    UPDATE_FAILED = "update-failed"

    __str__ = str.__str__


StateAmazonElasticComputeCloudInstanceConnectEndpointApiOrStr: TypeAlias = Annotated[
    StateAmazonElasticComputeCloudInstanceConnectEndpointApi | str,
    open_enum_validator(StateAmazonElasticComputeCloudInstanceConnectEndpointApi),
]
