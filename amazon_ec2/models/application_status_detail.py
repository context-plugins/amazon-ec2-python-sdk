from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .application_status_reason import ApplicationStatusReason, ApplicationStatusReasonDict
from .enums.aggregation import AggregationOrStr
from .enums.status_application_status_detail import StatusApplicationStatusDetailOrStr


class ApplicationStatusDetail(SdkBaseModel):
    application_status_check_id: Optional[str] = Field(default=UNSET, alias="ApplicationStatusCheckId")
    """The ID of the application status check."""

    check_update_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CheckUpdateTime")
    """The date and time when the check was last updated."""

    aggregation: Optional[AggregationOrStr] = Field(default=UNSET, alias="Aggregation")
    """The aggregation setting for the application status check. When set to included, the result of this check
    contributes to the instance-level application status. When set to excluded, the check runs independently and does
    not affect the instance-level status."""

    status: Optional[StatusApplicationStatusDetailOrStr] = Field(default=UNSET, alias="Status")
    """The status of the individual application status check. Possible values: passed – The check reached its success
    threshold. failed – The check reached its failure threshold. initializing – The check is initializing or has not
    reached a success or failure threshold. insufficient-data – The check does not have enough data to determine a
    result. not-applicable – The check does not apply to the instance. This value reflects the check result and is not
    affected by aggregation or suppression."""

    status_time_stamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StatusTimeStamp")
    """The date and time of the last status update for this check."""

    status_since: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StatusSince")
    """The date and time when the current status started for this check."""

    reason: Optional[ApplicationStatusReason] = Field(default=UNSET, alias="Reason")


class ApplicationStatusDetailDict(TypedDict):
    application_status_check_id: NotRequired[str]
    check_update_time: NotRequired[RFC3339DateTime]
    aggregation: NotRequired[AggregationOrStr]
    status: NotRequired[StatusApplicationStatusDetailOrStr]
    status_time_stamp: NotRequired[RFC3339DateTime]
    status_since: NotRequired[RFC3339DateTime]
    reason: NotRequired[ApplicationStatusReasonDict]
