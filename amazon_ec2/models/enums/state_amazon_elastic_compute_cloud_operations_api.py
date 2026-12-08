from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonElasticComputeCloudOperationsApi(str, Enum):
    """The current state of the account-level VPC Encryption Control configuration."""

    DEFAULT_STATE = "default-state"
    TRANSITIONS_IN_PROGRESS = "transitions-in-progress"
    TRANSITIONS_PARTIALLY_SUCCESSFUL = "transitions-partially-successful"
    TRANSITIONS_SUCCESSFUL = "transitions-successful"
    TRANSITIONS_FAILED = "transitions-failed"

    __str__ = str.__str__


StateAmazonElasticComputeCloudOperationsApiOrStr: TypeAlias = Annotated[
    StateAmazonElasticComputeCloudOperationsApi | str, open_enum_validator(StateAmazonElasticComputeCloudOperationsApi)
]
