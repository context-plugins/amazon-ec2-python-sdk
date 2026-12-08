from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_usage_report_entry import ImageUsageReportEntry, ImageUsageReportEntryDict


class DescribeImageUsageReportEntriesResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""

    image_usage_report_entries: Optional[list[ImageUsageReportEntry]] = Field(
        default=UNSET, alias="ImageUsageReportEntries"
    )
    """The content of the usage reports."""


class DescribeImageUsageReportEntriesResultDict(TypedDict):
    next_token: NotRequired[str]
    image_usage_report_entries: NotRequired[list[ImageUsageReportEntryDict]]
