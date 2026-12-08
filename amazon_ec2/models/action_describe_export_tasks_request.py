from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeExportTasksRequest(SdkBaseModel):
    action: Literal["DescribeExportTasks"] = Field(default="DescribeExportTasks", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """the filters for the export tasks."""

    export_task_ids: Optional[list[str]] = Field(default=UNSET, alias="ExportTaskIds")
    """The export task IDs."""


class ActionDescribeExportTasksRequestDict(TypedDict):
    action: Literal["DescribeExportTasks"]
    version: Literal["2016-11-15"]
    filters: NotRequired[list[FilterDict]]
    export_task_ids: NotRequired[list[str]]
