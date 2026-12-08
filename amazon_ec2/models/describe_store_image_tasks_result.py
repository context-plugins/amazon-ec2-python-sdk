from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .store_image_task_result import StoreImageTaskResult, StoreImageTaskResultDict


class DescribeStoreImageTasksResult(SdkBaseModel):
    store_image_task_results: Optional[list[StoreImageTaskResult]] = Field(default=UNSET, alias="StoreImageTaskResults")
    """The information about the AMI store tasks."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""


class DescribeStoreImageTasksResultDict(TypedDict):
    store_image_task_results: NotRequired[list[StoreImageTaskResultDict]]
    next_token: NotRequired[str]
