from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateImageUsageReportResult(SdkBaseModel):
    report_id: Optional[str] = Field(default=UNSET, alias="ReportId")
    """The ID of the report."""


class CreateImageUsageReportResultDict(TypedDict):
    report_id: NotRequired[str]
