from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.task_state_replace_root_volume_task import TaskStateReplaceRootVolumeTaskOrStr
from .tag_model import TagModel, TagModelDict


class ReplaceRootVolumeTask(SdkBaseModel):
    replace_root_volume_task_id: Optional[str] = Field(default=UNSET, alias="ReplaceRootVolumeTaskId")
    """The ID of the root volume replacement task."""

    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of the instance for which the root volume replacement task was created."""

    task_state: Optional[TaskStateReplaceRootVolumeTaskOrStr] = Field(default=UNSET, alias="TaskState")
    """The state of the task. The task can be in one of the following states: pending - the replacement volume is being
    created. in-progress - the original volume is being detached and the replacement volume is being attached. succeeded
    - the replacement volume has been successfully attached to the instance and the instance is available. failing - the
    replacement task is in the process of failing. failed - the replacement task has failed but the original root volume
    is still attached. failing-detached - the replacement task is in the process of failing. The instance might have no
    root volume attached"""

    start_time: Optional[str] = Field(default=UNSET, alias="StartTime")
    """The time the task was started."""

    complete_time: Optional[str] = Field(default=UNSET, alias="CompleteTime")
    """The time the task completed."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags assigned to the task."""

    image_id: Optional[str] = Field(default=UNSET, alias="ImageId")
    """The ID of the AMI used to create the replacement root volume."""

    snapshot_id: Optional[str] = Field(default=UNSET, alias="SnapshotId")
    """The ID of the snapshot used to create the replacement root volume."""

    delete_replaced_root_volume: Optional[bool] = Field(default=UNSET, alias="DeleteReplacedRootVolume")
    """Indicates whether the original root volume is to be deleted after the root volume replacement task completes."""


class ReplaceRootVolumeTaskDict(TypedDict):
    replace_root_volume_task_id: NotRequired[str]
    instance_id: NotRequired[str]
    task_state: NotRequired[TaskStateReplaceRootVolumeTaskOrStr]
    start_time: NotRequired[str]
    complete_time: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    image_id: NotRequired[str]
    snapshot_id: NotRequired[str]
    delete_replaced_root_volume: NotRequired[bool]
