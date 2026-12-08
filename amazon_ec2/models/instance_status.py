from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .application_status_summary import ApplicationStatusSummary, ApplicationStatusSummaryDict
from .ebs_status_summary import EbsStatusSummary, EbsStatusSummaryDict
from .instance_state import InstanceState, InstanceStateDict
from .instance_status_event import InstanceStatusEvent, InstanceStatusEventDict
from .instance_status_summary import InstanceStatusSummary, InstanceStatusSummaryDict
from .operator_response import OperatorResponse, OperatorResponseDict
from .performance_status_summary import PerformanceStatusSummary, PerformanceStatusSummaryDict


class InstanceStatus(SdkBaseModel):
    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone of the instance."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The ID of the Availability Zone of the instance."""

    outpost_arn: Optional[str] = Field(default=UNSET, alias="OutpostArn")
    """The Amazon Resource Name (ARN) of the Outpost."""

    operator: Optional[OperatorResponse] = Field(default=UNSET, alias="Operator")
    events: Optional[list[InstanceStatusEvent]] = Field(default=UNSET, alias="Events")
    """Any scheduled events associated with the instance."""

    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of the instance."""

    instance_state: Optional[InstanceState] = Field(default=UNSET, alias="InstanceState")
    instance_status: Optional[InstanceStatusSummary] = Field(default=UNSET, alias="InstanceStatus")
    system_status: Optional[InstanceStatusSummary] = Field(default=UNSET, alias="SystemStatus")
    attached_ebs_status: Optional[EbsStatusSummary] = Field(default=UNSET, alias="AttachedEbsStatus")
    application_status: Optional[ApplicationStatusSummary] = Field(default=UNSET, alias="ApplicationStatus")
    performance_status: Optional[PerformanceStatusSummary] = Field(default=UNSET, alias="PerformanceStatus")


class InstanceStatusDict(TypedDict):
    availability_zone: NotRequired[str]
    availability_zone_id: NotRequired[str]
    outpost_arn: NotRequired[str]
    operator: NotRequired[OperatorResponseDict]
    events: NotRequired[list[InstanceStatusEventDict]]
    instance_id: NotRequired[str]
    instance_state: NotRequired[InstanceStateDict]
    instance_status: NotRequired[InstanceStatusSummaryDict]
    system_status: NotRequired[InstanceStatusSummaryDict]
    attached_ebs_status: NotRequired[EbsStatusSummaryDict]
    application_status: NotRequired[ApplicationStatusSummaryDict]
    performance_status: NotRequired[PerformanceStatusSummaryDict]
