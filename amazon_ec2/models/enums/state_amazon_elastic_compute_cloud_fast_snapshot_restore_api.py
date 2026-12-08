from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonElasticComputeCloudFastSnapshotRestoreApi(str, Enum):
    """The state of fast snapshot restores."""

    ENABLING = "enabling"
    OPTIMIZING = "optimizing"
    ENABLED = "enabled"
    DISABLING = "disabling"
    DISABLED = "disabled"

    __str__ = str.__str__


StateAmazonElasticComputeCloudFastSnapshotRestoreApiOrStr: TypeAlias = Annotated[
    StateAmazonElasticComputeCloudFastSnapshotRestoreApi | str,
    open_enum_validator(StateAmazonElasticComputeCloudFastSnapshotRestoreApi),
]
