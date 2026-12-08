from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_elastic_compute_cloud_declarative_policies_report_api import (
    StatusAmazonElasticComputeCloudDeclarativePoliciesReportApiOrStr,
)
from .tag_model import TagModel, TagModelDict


class DeclarativePoliciesReport(SdkBaseModel):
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

    status: Optional[StatusAmazonElasticComputeCloudDeclarativePoliciesReportApiOrStr] = Field(
        default=UNSET, alias="Status"
    )
    """The current status of the report."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Any tags assigned to the report."""


class DeclarativePoliciesReportDict(TypedDict):
    report_id: NotRequired[str]
    s3_bucket: NotRequired[str]
    s3_prefix: NotRequired[str]
    target_id: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    status: NotRequired[StatusAmazonElasticComputeCloudDeclarativePoliciesReportApiOrStr]
    tags: NotRequired[list[TagModelDict]]
