from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonElasticComputeCloudSnapshotApi(str, Enum):
    """Current state of the snapshot."""

    PENDING = "pending"
    COMPLETED = "completed"
    ERROR = "error"
    RECOVERABLE = "recoverable"
    RECOVERING = "recovering"

    __str__ = str.__str__


StateAmazonElasticComputeCloudSnapshotApiOrStr: TypeAlias = Annotated[
    StateAmazonElasticComputeCloudSnapshotApi | str, open_enum_validator(StateAmazonElasticComputeCloudSnapshotApi)
]
