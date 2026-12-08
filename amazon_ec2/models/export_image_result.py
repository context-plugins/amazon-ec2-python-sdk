from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.disk_image_format_export_image_result import DiskImageFormatExportImageResultOrStr
from .export_task_s3_location import ExportTaskS3Location, ExportTaskS3LocationDict
from .tag_model import TagModel, TagModelDict


class ExportImageResult(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the image being exported."""

    disk_image_format: Optional[DiskImageFormatExportImageResultOrStr] = Field(default=UNSET, alias="DiskImageFormat")
    """The disk image format for the exported image."""

    export_image_task_id: Optional[str] = Field(default=UNSET, alias="ExportImageTaskId")
    """The ID of the export image task."""

    image_id: Optional[str] = Field(default=UNSET, alias="ImageId")
    """The ID of the image."""

    role_name: Optional[str] = Field(default=UNSET, alias="RoleName")
    """The name of the role that grants VM Import/Export permission to export images to your Amazon S3 bucket."""

    progress: Optional[str] = Field(default=UNSET, alias="Progress")
    """The percent complete of the export image task."""

    s3_export_location: Optional[ExportTaskS3Location] = Field(default=UNSET, alias="S3ExportLocation")
    status: Optional[str] = Field(default=UNSET, alias="Status")
    """The status of the export image task. The possible values are active, completed, deleting, and deleted."""

    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """The status message for the export image task."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Any tags assigned to the export image task."""


class ExportImageResultDict(TypedDict):
    description: NotRequired[str]
    disk_image_format: NotRequired[DiskImageFormatExportImageResultOrStr]
    export_image_task_id: NotRequired[str]
    image_id: NotRequired[str]
    role_name: NotRequired[str]
    progress: NotRequired[str]
    s3_export_location: NotRequired[ExportTaskS3LocationDict]
    status: NotRequired[str]
    status_message: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
