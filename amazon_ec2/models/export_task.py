from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_export_task import StateExportTaskOrStr
from .export_to_s3_task import ExportToS3Task, ExportToS3TaskDict
from .instance_export_details import InstanceExportDetails, InstanceExportDetailsDict
from .tag_model import TagModel, TagModelDict


class ExportTask(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the resource being exported."""

    export_task_id: Optional[str] = Field(default=UNSET, alias="ExportTaskId")
    """The ID of the export task."""

    export_to_s3_task: Optional[ExportToS3Task] = Field(default=UNSET, alias="ExportToS3Task")
    instance_export_details: Optional[InstanceExportDetails] = Field(default=UNSET, alias="InstanceExportDetails")
    state: Optional[StateExportTaskOrStr] = Field(default=UNSET, alias="State")
    """The state of the export task."""

    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """The status message related to the export task."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags for the export task."""


class ExportTaskDict(TypedDict):
    description: NotRequired[str]
    export_task_id: NotRequired[str]
    export_to_s3_task: NotRequired[ExportToS3TaskDict]
    instance_export_details: NotRequired[InstanceExportDetailsDict]
    state: NotRequired[StateExportTaskOrStr]
    status_message: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
