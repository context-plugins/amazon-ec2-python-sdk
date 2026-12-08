from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ImageUsageReportEntry(SdkBaseModel):
    resource_type: Optional[str] = Field(default=UNSET, alias="ResourceType")
    """The type of resource (ec2:Instance or ec2:LaunchTemplate)."""

    report_id: Optional[str] = Field(default=UNSET, alias="ReportId")
    """The ID of the report."""

    usage_count: Optional[int] = Field(default=UNSET, alias="UsageCount")
    """The number of times resources of this type reference this image in the account."""

    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The ID of the account that uses the image."""

    image_id: Optional[str] = Field(default=UNSET, alias="ImageId")
    """The ID of the image."""

    report_creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ReportCreationTime")
    """The date and time the report creation was initiated."""


class ImageUsageReportEntryDict(TypedDict):
    resource_type: NotRequired[str]
    report_id: NotRequired[str]
    usage_count: NotRequired[int]
    account_id: NotRequired[str]
    image_id: NotRequired[str]
    report_creation_time: NotRequired[RFC3339DateTime]
