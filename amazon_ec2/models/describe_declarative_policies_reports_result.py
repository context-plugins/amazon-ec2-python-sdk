from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .declarative_policies_report import DeclarativePoliciesReport, DeclarativePoliciesReportDict


class DescribeDeclarativePoliciesReportsResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""

    reports: Optional[list[DeclarativePoliciesReport]] = Field(default=UNSET, alias="Reports")
    """The report metadata."""


class DescribeDeclarativePoliciesReportsResultDict(TypedDict):
    next_token: NotRequired[str]
    reports: NotRequired[list[DeclarativePoliciesReportDict]]
