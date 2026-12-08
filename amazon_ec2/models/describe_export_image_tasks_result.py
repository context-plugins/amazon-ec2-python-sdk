from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .export_image_task import ExportImageTask, ExportImageTaskDict


class DescribeExportImageTasksResult(SdkBaseModel):
    export_image_tasks: Optional[list[ExportImageTask]] = Field(default=UNSET, alias="ExportImageTasks")
    """Information about the export image tasks."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to get the next page of results. This value is null when there are no more results to return."""


class DescribeExportImageTasksResultDict(TypedDict):
    export_image_tasks: NotRequired[list[ExportImageTaskDict]]
    next_token: NotRequired[str]
