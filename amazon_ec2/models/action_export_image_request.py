from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.disk_image_format import DiskImageFormatOrStr
from .export_task_s3_location_request import ExportTaskS3LocationRequest, ExportTaskS3LocationRequestDict
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionExportImageRequest(SdkBaseModel):
    action: Literal["ExportImage"] = Field(default="ExportImage", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Token to enable idempotency for export image requests."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the image being exported. The maximum length is 255 characters."""

    disk_image_format: DiskImageFormatOrStr = Field(alias="DiskImageFormat")
    """The disk image format."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    image_id: str = Field(alias="ImageId")
    """The ID of the image."""

    s3_export_location: ExportTaskS3LocationRequest = Field(alias="S3ExportLocation")
    role_name: Optional[str] = Field(default=UNSET, alias="RoleName")
    """The name of the role that grants VM Import/Export permission to export images to your Amazon S3 bucket. If this
    parameter is not specified, the default role is named 'vmimport'."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply to the export image task during creation."""


class ActionExportImageRequestDict(TypedDict):
    action: Literal["ExportImage"]
    version: Literal["2016-11-15"]
    client_token: NotRequired[str]
    description: NotRequired[str]
    disk_image_format: DiskImageFormatOrStr
    dry_run: NotRequired[bool]
    image_id: str
    s3_export_location: ExportTaskS3LocationRequestDict
    role_name: NotRequired[str]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
