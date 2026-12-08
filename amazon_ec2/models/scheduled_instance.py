from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .scheduled_instance_recurrence import ScheduledInstanceRecurrence, ScheduledInstanceRecurrenceDict


class ScheduledInstance(SdkBaseModel):
    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone."""

    create_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateDate")
    """The date when the Scheduled Instance was purchased."""

    hourly_price: Optional[str] = Field(default=UNSET, alias="HourlyPrice")
    """The hourly price for a single instance."""

    instance_count: Optional[int] = Field(default=UNSET, alias="InstanceCount")
    """The number of instances."""

    instance_type: Optional[str] = Field(default=UNSET, alias="InstanceType")
    """The instance type."""

    network_platform: Optional[str] = Field(default=UNSET, alias="NetworkPlatform")
    """The network platform."""

    next_slot_start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="NextSlotStartTime")
    """The time for the next schedule to start."""

    platform: Optional[str] = Field(default=UNSET, alias="Platform")
    """The platform (Linux/UNIX or Windows)."""

    previous_slot_end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="PreviousSlotEndTime")
    """The time that the previous schedule ended or will end."""

    recurrence: Optional[ScheduledInstanceRecurrence] = Field(default=UNSET, alias="Recurrence")
    scheduled_instance_id: Optional[str] = Field(default=UNSET, alias="ScheduledInstanceId")
    """The Scheduled Instance ID."""

    slot_duration_in_hours: Optional[int] = Field(default=UNSET, alias="SlotDurationInHours")
    """The number of hours in the schedule."""

    term_end_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="TermEndDate")
    """The end date for the Scheduled Instance."""

    term_start_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="TermStartDate")
    """The start date for the Scheduled Instance."""

    total_scheduled_instance_hours: Optional[int] = Field(default=UNSET, alias="TotalScheduledInstanceHours")
    """The total number of hours for a single instance for the entire term."""


class ScheduledInstanceDict(TypedDict):
    availability_zone: NotRequired[str]
    create_date: NotRequired[RFC3339DateTime]
    hourly_price: NotRequired[str]
    instance_count: NotRequired[int]
    instance_type: NotRequired[str]
    network_platform: NotRequired[str]
    next_slot_start_time: NotRequired[RFC3339DateTime]
    platform: NotRequired[str]
    previous_slot_end_time: NotRequired[RFC3339DateTime]
    recurrence: NotRequired[ScheduledInstanceRecurrenceDict]
    scheduled_instance_id: NotRequired[str]
    slot_duration_in_hours: NotRequired[int]
    term_end_date: NotRequired[RFC3339DateTime]
    term_start_date: NotRequired[RFC3339DateTime]
    total_scheduled_instance_hours: NotRequired[int]
