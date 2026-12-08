from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeBundleTasksRequest(SdkBaseModel):
    action: Literal["DescribeBundleTasks"] = Field(default="DescribeBundleTasks", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    bundle_ids: Optional[list[str]] = Field(default=UNSET, alias="BundleIds")
    """The bundle task IDs. Default: Describes all your bundle tasks."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. bundle-id - The ID of the bundle task. error-code - If the task failed, the error code returned.
    error-message - If the task failed, the error message returned. instance-id - The ID of the instance. progress - The
    level of task completion, as a percentage (for example, 20%). s3-bucket - The Amazon S3 bucket to store the AMI.
    s3-prefix - The beginning of the AMI name. start-time - The time the task started (for example,
    2013-09-15T17:15:20.000Z). state - The state of the task (pending | waiting-for-shutdown | bundling | storing |
    cancelling | complete | failed). update-time - The t"""


class ActionDescribeBundleTasksRequestDict(TypedDict):
    action: Literal["DescribeBundleTasks"]
    version: Literal["2016-11-15"]
    bundle_ids: NotRequired[list[str]]
    dry_run: NotRequired[bool]
    filters: NotRequired[list[FilterDict]]
