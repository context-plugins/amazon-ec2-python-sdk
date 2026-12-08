from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .attribute_summary import AttributeSummary, AttributeSummaryDict


class GetDeclarativePoliciesReportSummaryResult(SdkBaseModel):
    report_id: Optional[str] = Field(default=UNSET, alias="ReportId")
    """The ID of the report."""

    s3_bucket: Optional[str] = Field(default=UNSET, alias="S3Bucket")
    """The name of the Amazon S3 bucket where the report is located."""

    s3_prefix: Optional[str] = Field(default=UNSET, alias="S3Prefix")
    """The prefix for your S3 object."""

    target_id: Optional[str] = Field(default=UNSET, alias="TargetId")
    """The root ID, organizational unit ID, or account ID. Format: For root: r-ab12 For OU: ou-ab12-cdef1234 For
    account: 123456789012"""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The time when the report generation started."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """The time when the report generation ended."""

    number_of_accounts: Optional[int] = Field(default=UNSET, alias="NumberOfAccounts")
    """The total number of accounts associated with the specified targetId."""

    number_of_failed_accounts: Optional[int] = Field(default=UNSET, alias="NumberOfFailedAccounts")
    """The number of accounts where attributes could not be retrieved in any Region."""

    attribute_summaries: Optional[list[AttributeSummary]] = Field(default=UNSET, alias="AttributeSummaries")
    """The attributes described in the report."""


class GetDeclarativePoliciesReportSummaryResultDict(TypedDict):
    report_id: NotRequired[str]
    s3_bucket: NotRequired[str]
    s3_prefix: NotRequired[str]
    target_id: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    number_of_accounts: NotRequired[int]
    number_of_failed_accounts: NotRequired[int]
    attribute_summaries: NotRequired[list[AttributeSummaryDict]]
