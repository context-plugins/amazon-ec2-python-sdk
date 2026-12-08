from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .scheduled_instance_recurrence import ScheduledInstanceRecurrence, ScheduledInstanceRecurrenceDict


class ScheduledInstanceAvailability(SdkBaseModel):
    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone."""

    available_instance_count: Optional[int] = Field(default=UNSET, alias="AvailableInstanceCount")
    """The number of available instances."""

    first_slot_start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="FirstSlotStartTime")
    """The time period for the first schedule to start."""

    hourly_price: Optional[str] = Field(default=UNSET, alias="HourlyPrice")
    """The hourly price for a single instance."""

    instance_type: Optional[str] = Field(default=UNSET, alias="InstanceType")
    """The instance type. You can specify one of the C3, C4, M4, or R3 instance types."""

    max_term_duration_in_days: Optional[int] = Field(default=UNSET, alias="MaxTermDurationInDays")
    """The maximum term. The only possible value is 365 days."""

    min_term_duration_in_days: Optional[int] = Field(default=UNSET, alias="MinTermDurationInDays")
    """The minimum term. The only possible value is 365 days."""

    network_platform: Optional[str] = Field(default=UNSET, alias="NetworkPlatform")
    """The network platform."""

    platform: Optional[str] = Field(default=UNSET, alias="Platform")
    """The platform (Linux/UNIX or Windows)."""

    purchase_token: Optional[str] = Field(default=UNSET, alias="PurchaseToken")
    """The purchase token. This token expires in two hours."""

    recurrence: Optional[ScheduledInstanceRecurrence] = Field(default=UNSET, alias="Recurrence")
    slot_duration_in_hours: Optional[int] = Field(default=UNSET, alias="SlotDurationInHours")
    """The number of hours in the schedule."""

    total_scheduled_instance_hours: Optional[int] = Field(default=UNSET, alias="TotalScheduledInstanceHours")
    """The total number of hours for a single instance for the entire term."""


class ScheduledInstanceAvailabilityDict(TypedDict):
    availability_zone: NotRequired[str]
    available_instance_count: NotRequired[int]
    first_slot_start_time: NotRequired[RFC3339DateTime]
    hourly_price: NotRequired[str]
    instance_type: NotRequired[str]
    max_term_duration_in_days: NotRequired[int]
    min_term_duration_in_days: NotRequired[int]
    network_platform: NotRequired[str]
    platform: NotRequired[str]
    purchase_token: NotRequired[str]
    recurrence: NotRequired[ScheduledInstanceRecurrenceDict]
    slot_duration_in_hours: NotRequired[int]
    total_scheduled_instance_hours: NotRequired[int]
