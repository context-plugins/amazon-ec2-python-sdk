from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .export_task import ExportTask, ExportTaskDict


class DescribeExportTasksResult(SdkBaseModel):
    export_tasks: Optional[list[ExportTask]] = Field(default=UNSET, alias="ExportTasks")
    """Information about the export tasks."""


class DescribeExportTasksResultDict(TypedDict):
    export_tasks: NotRequired[list[ExportTaskDict]]
