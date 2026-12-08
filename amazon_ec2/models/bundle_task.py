from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .bundle_task_error import BundleTaskError, BundleTaskErrorDict
from .enums.state_bundle_task import StateBundleTaskOrStr
from .storage import Storage, StorageDict


class BundleTask(SdkBaseModel):
    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of the instance associated with this bundle task."""

    bundle_id: Optional[str] = Field(default=UNSET, alias="BundleId")
    """The ID of the bundle task."""

    state: Optional[StateBundleTaskOrStr] = Field(default=UNSET, alias="State")
    """The state of the task."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The time this task started."""

    update_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdateTime")
    """The time of the most recent update for the task."""

    storage: Optional[Storage] = Field(default=UNSET, alias="Storage")
    progress: Optional[str] = Field(default=UNSET, alias="Progress")
    """The level of task completion, as a percent (for example, 20%)."""

    bundle_task_error: Optional[BundleTaskError] = Field(default=UNSET, alias="BundleTaskError")


class BundleTaskDict(TypedDict):
    instance_id: NotRequired[str]
    bundle_id: NotRequired[str]
    state: NotRequired[StateBundleTaskOrStr]
    start_time: NotRequired[RFC3339DateTime]
    update_time: NotRequired[RFC3339DateTime]
    storage: NotRequired[StorageDict]
    progress: NotRequired[str]
    bundle_task_error: NotRequired[BundleTaskErrorDict]
