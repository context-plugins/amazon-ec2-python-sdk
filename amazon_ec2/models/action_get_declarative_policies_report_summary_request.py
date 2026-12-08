from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionGetDeclarativePoliciesReportSummaryRequest(SdkBaseModel):
    action: Literal["GetDeclarativePoliciesReportSummary"] = Field(
        default="GetDeclarativePoliciesReportSummary", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    report_id: str = Field(alias="ReportId")
    """The ID of the report."""


class ActionGetDeclarativePoliciesReportSummaryRequestDict(TypedDict):
    action: Literal["GetDeclarativePoliciesReportSummary"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    report_id: str
