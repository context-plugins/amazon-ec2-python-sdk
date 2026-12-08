from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionCancelDeclarativePoliciesReportRequest(SdkBaseModel):
    action: Literal["CancelDeclarativePoliciesReport"] = Field(
        default="CancelDeclarativePoliciesReport", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    report_id: str = Field(alias="ReportId")
    """The ID of the report."""


class ActionCancelDeclarativePoliciesReportRequestDict(TypedDict):
    action: Literal["CancelDeclarativePoliciesReport"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    report_id: str
