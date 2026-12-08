from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonElasticComputeCloudManagedPrefixListApi(str, Enum):
    """The current state of the prefix list."""

    CREATE_IN_PROGRESS = "create-in-progress"
    CREATE_COMPLETE = "create-complete"
    CREATE_FAILED = "create-failed"
    MODIFY_IN_PROGRESS = "modify-in-progress"
    MODIFY_COMPLETE = "modify-complete"
    MODIFY_FAILED = "modify-failed"
    RESTORE_IN_PROGRESS = "restore-in-progress"
    RESTORE_COMPLETE = "restore-complete"
    RESTORE_FAILED = "restore-failed"
    DELETE_IN_PROGRESS = "delete-in-progress"
    DELETE_COMPLETE = "delete-complete"
    DELETE_FAILED = "delete-failed"

    __str__ = str.__str__


StateAmazonElasticComputeCloudManagedPrefixListApiOrStr: TypeAlias = Annotated[
    StateAmazonElasticComputeCloudManagedPrefixListApi | str,
    open_enum_validator(StateAmazonElasticComputeCloudManagedPrefixListApi),
]
