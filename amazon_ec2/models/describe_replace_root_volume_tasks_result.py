from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .replace_root_volume_task import ReplaceRootVolumeTask, ReplaceRootVolumeTaskDict


class DescribeReplaceRootVolumeTasksResult(SdkBaseModel):
    replace_root_volume_tasks: Optional[list[ReplaceRootVolumeTask]] = Field(
        default=UNSET, alias="ReplaceRootVolumeTasks"
    )
    """Information about the root volume replacement task."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""


class DescribeReplaceRootVolumeTasksResultDict(TypedDict):
    replace_root_volume_tasks: NotRequired[list[ReplaceRootVolumeTaskDict]]
    next_token: NotRequired[str]
