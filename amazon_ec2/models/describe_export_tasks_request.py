from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class DescribeExportTasksRequest(SdkBaseModel):
    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """the filters for the export tasks."""

    export_task_ids: Optional[list[str]] = Field(default=UNSET, alias="ExportTaskIds")
    """The export task IDs."""


class DescribeExportTasksRequestDict(TypedDict):
    filters: NotRequired[list[FilterDict]]
    export_task_ids: NotRequired[list[str]]
