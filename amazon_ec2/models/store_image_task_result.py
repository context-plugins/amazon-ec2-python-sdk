from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class StoreImageTaskResult(SdkBaseModel):
    ami_id: Optional[str] = Field(default=UNSET, alias="AmiId")
    """The ID of the AMI that is being stored."""

    task_start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="TaskStartTime")
    """The time the task started."""

    bucket: Optional[str] = Field(default=UNSET, alias="Bucket")
    """The name of the Amazon S3 bucket that contains the stored AMI object."""

    s3object_key: Optional[str] = Field(default=UNSET, alias="S3objectKey")
    """The name of the stored AMI object in the bucket."""

    progress_percentage: Optional[int] = Field(default=UNSET, alias="ProgressPercentage")
    """The progress of the task as a percentage."""

    store_task_state: Optional[str] = Field(default=UNSET, alias="StoreTaskState")
    """The state of the store task (InProgress, Completed, or Failed)."""

    store_task_failure_reason: Optional[str] = Field(default=UNSET, alias="StoreTaskFailureReason")
    """If the tasks fails, the reason for the failure is returned. If the task succeeds, null is returned."""


class StoreImageTaskResultDict(TypedDict):
    ami_id: NotRequired[str]
    task_start_time: NotRequired[RFC3339DateTime]
    bucket: NotRequired[str]
    s3object_key: NotRequired[str]
    progress_percentage: NotRequired[int]
    store_task_state: NotRequired[str]
    store_task_failure_reason: NotRequired[str]
