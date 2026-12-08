from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.tenancy_capacity_block_offering import TenancyCapacityBlockOfferingOrStr


class CapacityBlockOffering(SdkBaseModel):
    capacity_block_offering_id: Optional[str] = Field(default=UNSET, alias="CapacityBlockOfferingId")
    """The ID of the Capacity Block offering."""

    instance_type: Optional[str] = Field(default=UNSET, alias="InstanceType")
    """The instance type of the Capacity Block offering."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone of the Capacity Block offering."""

    instance_count: Optional[int] = Field(default=UNSET, alias="InstanceCount")
    """The number of instances in the Capacity Block offering."""

    start_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartDate")
    """The start date of the Capacity Block offering."""

    end_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndDate")
    """The end date of the Capacity Block offering."""

    capacity_block_duration_hours: Optional[int] = Field(default=UNSET, alias="CapacityBlockDurationHours")
    """The number of hours (in addition to capacityBlockDurationMinutes) for the duration of the Capacity Block
    reservation. For example, if a Capacity Block starts at 04:55 and ends at 11:30, the hours field would be 6."""

    upfront_fee: Optional[str] = Field(default=UNSET, alias="UpfrontFee")
    """The total price to be paid up front."""

    currency_code: Optional[str] = Field(default=UNSET, alias="CurrencyCode")
    """The currency of the payment for the Capacity Block."""

    tenancy: Optional[TenancyCapacityBlockOfferingOrStr] = Field(default=UNSET, alias="Tenancy")
    """The tenancy of the Capacity Block."""

    ultraserver_type: Optional[str] = Field(default=UNSET, alias="UltraserverType")
    """The EC2 UltraServer type of the Capacity Block offering."""

    ultraserver_count: Optional[int] = Field(default=UNSET, alias="UltraserverCount")
    """The number of EC2 UltraServers in the offering."""

    capacity_block_duration_minutes: Optional[int] = Field(default=UNSET, alias="CapacityBlockDurationMinutes")
    """The number of minutes (in addition to capacityBlockDurationHours) for the duration of the Capacity Block
    reservation. For example, if a Capacity Block starts at 08:55 and ends at 11:30, the minutes field would be 35."""

    zone_type: Optional[str] = Field(default=UNSET, alias="ZoneType")
    """The type of zone where the Capacity Block offering is available."""


class CapacityBlockOfferingDict(TypedDict):
    capacity_block_offering_id: NotRequired[str]
    instance_type: NotRequired[str]
    availability_zone: NotRequired[str]
    instance_count: NotRequired[int]
    start_date: NotRequired[RFC3339DateTime]
    end_date: NotRequired[RFC3339DateTime]
    capacity_block_duration_hours: NotRequired[int]
    upfront_fee: NotRequired[str]
    currency_code: NotRequired[str]
    tenancy: NotRequired[TenancyCapacityBlockOfferingOrStr]
    ultraserver_type: NotRequired[str]
    ultraserver_count: NotRequired[int]
    capacity_block_duration_minutes: NotRequired[int]
    zone_type: NotRequired[str]
