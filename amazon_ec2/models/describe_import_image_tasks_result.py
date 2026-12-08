from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .import_image_task import ImportImageTask, ImportImageTaskDict


class DescribeImportImageTasksResult(SdkBaseModel):
    import_image_tasks: Optional[list[ImportImageTask]] = Field(default=UNSET, alias="ImportImageTasks")
    """A list of zero or more import image tasks that are currently active or were completed or canceled in the previous
    7 days."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to get the next page of results. This value is null when there are no more results to return."""


class DescribeImportImageTasksResultDict(TypedDict):
    import_image_tasks: NotRequired[list[ImportImageTaskDict]]
    next_token: NotRequired[str]
