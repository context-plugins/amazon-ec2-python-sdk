from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.reason_code import ReasonCodeOrStr
from .enums.status_without_initializing import StatusWithoutInitializingOrStr


class ActionReportInstanceStatusRequest(SdkBaseModel):
    action: Literal["ReportInstanceStatus"] = Field(default="ReportInstanceStatus", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the operation, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    instances: list[str] = Field(alias="Instances")
    """The instances."""

    status: StatusWithoutInitializingOrStr = Field(alias="Status")
    """The status of all instances listed."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The time at which the reported instance health state began."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """The time at which the reported instance health state ended."""

    reason_codes: list[ReasonCodeOrStr] = Field(alias="ReasonCodes")
    """The reason codes that describe the health state of your instance. instance-stuck-in-state: My instance is stuck
    in a state. unresponsive: My instance is unresponsive. not-accepting-credentials: My instance is not accepting my
    credentials. password-not-available: A password is not available for my instance. performance-network: My instance
    is experiencing performance problems that I believe are network related. performance-instance-store: My instance is
    experiencing performance problems that I believe are related to the instance stores. performance-ebs-volume: My
    instance is experiencing perfor"""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """Descriptive text about the health state of your instance."""


class ActionReportInstanceStatusRequestDict(TypedDict):
    action: Literal["ReportInstanceStatus"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    instances: list[str]
    status: StatusWithoutInitializingOrStr
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    reason_codes: list[ReasonCodeOrStr]
    description: NotRequired[str]
