from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeleteImageUsageReportRequest(SdkBaseModel):
    action: Literal["DeleteImageUsageReport"] = Field(default="DeleteImageUsageReport", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    report_id: str = Field(alias="ReportId")
    """The ID of the report to delete."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDeleteImageUsageReportRequestDict(TypedDict):
    action: Literal["DeleteImageUsageReport"]
    version: Literal["2016-11-15"]
    report_id: str
    dry_run: NotRequired[bool]
