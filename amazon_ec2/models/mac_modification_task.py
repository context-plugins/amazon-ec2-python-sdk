from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.task_state import TaskStateOrStr
from .enums.task_type import TaskTypeOrStr
from .mac_system_integrity_protection_configuration import (
    MacSystemIntegrityProtectionConfiguration,
    MacSystemIntegrityProtectionConfigurationDict,
)
from .tag_model import TagModel, TagModelDict


class MacModificationTask(SdkBaseModel):
    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of the Amazon EC2 Mac instance."""

    mac_modification_task_id: Optional[str] = Field(default=UNSET, alias="MacModificationTaskId")
    """The ID of task."""

    mac_system_integrity_protection_config: Optional[MacSystemIntegrityProtectionConfiguration] = Field(
        default=UNSET, alias="MacSystemIntegrityProtectionConfig"
    )
    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The date and time the task was created, in the UTC timezone (YYYY-MM-DDThh:mm:ss.sssZ)."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags assigned to the task."""

    task_state: Optional[TaskStateOrStr] = Field(default=UNSET, alias="TaskState")
    """The state of the task."""

    task_type: Optional[TaskTypeOrStr] = Field(default=UNSET, alias="TaskType")
    """The type of task."""


class MacModificationTaskDict(TypedDict):
    instance_id: NotRequired[str]
    mac_modification_task_id: NotRequired[str]
    mac_system_integrity_protection_config: NotRequired[MacSystemIntegrityProtectionConfigurationDict]
    start_time: NotRequired[RFC3339DateTime]
    tags: NotRequired[list[TagModelDict]]
    task_state: NotRequired[TaskStateOrStr]
    task_type: NotRequired[TaskTypeOrStr]
