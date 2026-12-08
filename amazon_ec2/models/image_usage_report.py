from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .image_usage_resource_type import ImageUsageResourceType, ImageUsageResourceTypeDict
from .tag_model import TagModel, TagModelDict


class ImageUsageReport(SdkBaseModel):
    image_id: Optional[str] = Field(default=UNSET, alias="ImageId")
    """The ID of the image that was specified when the report was created."""

    report_id: Optional[str] = Field(default=UNSET, alias="ReportId")
    """The ID of the report."""

    resource_types: Optional[list[ImageUsageResourceType]] = Field(default=UNSET, alias="ResourceTypes")
    """The resource types that were specified when the report was created."""

    account_ids: Optional[list[str]] = Field(default=UNSET, alias="AccountIds")
    """The IDs of the Amazon Web Services accounts that were specified when the report was created."""

    state: Optional[str] = Field(default=UNSET, alias="State")
    """The current state of the report. Possible values: available - The report is available to view. pending - The
    report is being created and not available to view. error - The report could not be created."""

    state_reason: Optional[str] = Field(default=UNSET, alias="StateReason")
    """Provides additional details when the report is in an error state."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The date and time when the report was created."""

    expiration_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ExpirationTime")
    """The date and time when Amazon EC2 will delete the report (30 days after the report was created)."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Any tags assigned to the report."""


class ImageUsageReportDict(TypedDict):
    image_id: NotRequired[str]
    report_id: NotRequired[str]
    resource_types: NotRequired[list[ImageUsageResourceTypeDict]]
    account_ids: NotRequired[list[str]]
    state: NotRequired[str]
    state_reason: NotRequired[str]
    creation_time: NotRequired[RFC3339DateTime]
    expiration_time: NotRequired[RFC3339DateTime]
    tags: NotRequired[list[TagModelDict]]
