from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonElasticComputeCloudIpamPrefixListResolverTargetApi(str, Enum):
    """The current state of the IPAM prefix list resolver target. Valid values include create-in-progress,
    create-complete, create-failed, modify-in-progress, modify-complete, modify-failed, delete-in-progress,
    delete-complete, and delete-failed."""

    CREATE_IN_PROGRESS = "create-in-progress"
    CREATE_COMPLETE = "create-complete"
    CREATE_FAILED = "create-failed"
    MODIFY_IN_PROGRESS = "modify-in-progress"
    MODIFY_COMPLETE = "modify-complete"
    MODIFY_FAILED = "modify-failed"
    SYNC_IN_PROGRESS = "sync-in-progress"
    SYNC_COMPLETE = "sync-complete"
    SYNC_FAILED = "sync-failed"
    DELETE_IN_PROGRESS = "delete-in-progress"
    DELETE_COMPLETE = "delete-complete"
    DELETE_FAILED = "delete-failed"
    ISOLATE_IN_PROGRESS = "isolate-in-progress"
    ISOLATE_COMPLETE = "isolate-complete"
    RESTORE_IN_PROGRESS = "restore-in-progress"

    __str__ = str.__str__


StateAmazonElasticComputeCloudIpamPrefixListResolverTargetApiOrStr: TypeAlias = Annotated[
    StateAmazonElasticComputeCloudIpamPrefixListResolverTargetApi | str,
    open_enum_validator(StateAmazonElasticComputeCloudIpamPrefixListResolverTargetApi),
]
