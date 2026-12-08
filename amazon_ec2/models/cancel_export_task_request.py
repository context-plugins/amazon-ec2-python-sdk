from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CancelExportTaskRequest(SdkBaseModel):
    export_task_id: str = Field(alias="ExportTaskId")
    """The ID of the export task. This is the ID returned by the CreateInstanceExportTask and ExportImage operations."""


class CancelExportTaskRequestDict(TypedDict):
    export_task_id: str
