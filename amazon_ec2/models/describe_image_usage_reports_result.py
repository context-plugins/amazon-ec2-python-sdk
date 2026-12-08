from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_usage_report import ImageUsageReport, ImageUsageReportDict


class DescribeImageUsageReportsResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""

    image_usage_reports: Optional[list[ImageUsageReport]] = Field(default=UNSET, alias="ImageUsageReports")
    """The image usage reports."""


class DescribeImageUsageReportsResultDict(TypedDict):
    next_token: NotRequired[str]
    image_usage_reports: NotRequired[list[ImageUsageReportDict]]
