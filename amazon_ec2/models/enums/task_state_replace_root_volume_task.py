from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TaskStateReplaceRootVolumeTask(str, Enum):
    """The state of the task. The task can be in one of the following states: pending - the replacement volume is being
    created. in-progress - the original volume is being detached and the replacement volume is being attached. succeeded
    - the replacement volume has been successfully attached to the instance and the instance is available. failing - the
    replacement task is in the process of failing. failed - the replacement task has failed but the original root volume
    is still attached. failing-detached - the replacement task is in the process of failing. The instance might have no
    root volume attached"""

    PENDING = "pending"
    IN_PROGRESS = "in-progress"
    FAILING = "failing"
    SUCCEEDED = "succeeded"
    FAILED = "failed"
    FAILED_DETACHED = "failed-detached"

    __str__ = str.__str__


TaskStateReplaceRootVolumeTaskOrStr: TypeAlias = Annotated[
    TaskStateReplaceRootVolumeTask | str, open_enum_validator(TaskStateReplaceRootVolumeTask)
]
