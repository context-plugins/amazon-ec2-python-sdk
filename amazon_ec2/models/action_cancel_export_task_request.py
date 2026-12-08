from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionCancelExportTaskRequest(SdkBaseModel):
    action: Literal["CancelExportTask"] = Field(default="CancelExportTask", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    export_task_id: str = Field(alias="ExportTaskId")
    """The ID of the export task. This is the ID returned by the CreateInstanceExportTask and ExportImage operations."""


class ActionCancelExportTaskRequestDict(TypedDict):
    action: Literal["CancelExportTask"]
    version: Literal["2016-11-15"]
    export_task_id: str
