from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .application_status_detail import ApplicationStatusDetail, ApplicationStatusDetailDict
from .enums.status_amazon_elastic_compute_cloud_operations_api import StatusAmazonElasticComputeCloudOperationsApiOrStr


class ApplicationStatus(SdkBaseModel):
    status: Optional[StatusAmazonElasticComputeCloudOperationsApiOrStr] = Field(default=UNSET, alias="Status")
    """The current instance-level application status. This status is derived from application status checks with
    Aggregation set to included. Possible values: ok – All included checks passed. impaired – At least one included
    check failed. initializing – At least one included check is initializing, and no included check is impaired.
    insufficient-data – At least one included check has insufficient data, and no included check is impaired or
    initializing. not-applicable – No checks with Aggregation set to included apply to the instance. suppressed –
    Application status reporting is suppressed for the inst"""

    status_time_stamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StatusTimeStamp")
    """The date and time of the last status update."""

    status_since: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StatusSince")
    """The date and time when the current status started."""

    resume_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ResumeAt")
    """The date and time when application status reporting resumes after suppression."""

    details: Optional[list[ApplicationStatusDetail]] = Field(default=UNSET, alias="Details")
    """Details about the application status checks for the instance."""


class ApplicationStatusDict(TypedDict):
    status: NotRequired[StatusAmazonElasticComputeCloudOperationsApiOrStr]
    status_time_stamp: NotRequired[RFC3339DateTime]
    status_since: NotRequired[RFC3339DateTime]
    resume_at: NotRequired[RFC3339DateTime]
    details: NotRequired[list[ApplicationStatusDetailDict]]
