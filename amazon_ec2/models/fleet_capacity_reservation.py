from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.instance_platform import InstancePlatformOrStr
from .enums.instance_type import InstanceTypeOrStr


class FleetCapacityReservation(SdkBaseModel):
    capacity_reservation_id: Optional[str] = Field(default=UNSET, alias="CapacityReservationId")
    """The ID of the Capacity Reservation."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The ID of the Availability Zone in which the Capacity Reservation reserves capacity."""

    instance_type: Optional[InstanceTypeOrStr] = Field(default=UNSET, alias="InstanceType")
    """The instance type for which the Capacity Reservation reserves capacity."""

    instance_platform: Optional[InstancePlatformOrStr] = Field(default=UNSET, alias="InstancePlatform")
    """The type of operating system for which the Capacity Reservation reserves capacity."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone in which the Capacity Reservation reserves capacity."""

    total_instance_count: Optional[int] = Field(default=UNSET, alias="TotalInstanceCount")
    """The total number of instances for which the Capacity Reservation reserves capacity."""

    fulfilled_capacity: Optional[float] = Field(default=UNSET, alias="FulfilledCapacity")
    """The number of capacity units fulfilled by the Capacity Reservation. For more information, see Total target
    capacity in the Amazon EC2 User Guide."""

    ebs_optimized: Optional[bool] = Field(default=UNSET, alias="EbsOptimized")
    """Indicates whether the Capacity Reservation reserves capacity for EBS-optimized instance types."""

    create_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateDate")
    """The date and time at which the Capacity Reservation was created."""

    weight: Optional[float] = Field(default=UNSET, alias="Weight")
    """The weight of the instance type in the Capacity Reservation Fleet. For more information, see Instance type weight
    in the Amazon EC2 User Guide."""

    priority: Optional[int] = Field(default=UNSET, alias="Priority")
    """The priority of the instance type in the Capacity Reservation Fleet. For more information, see Instance type
    priority in the Amazon EC2 User Guide."""


class FleetCapacityReservationDict(TypedDict):
    capacity_reservation_id: NotRequired[str]
    availability_zone_id: NotRequired[str]
    instance_type: NotRequired[InstanceTypeOrStr]
    instance_platform: NotRequired[InstancePlatformOrStr]
    availability_zone: NotRequired[str]
    total_instance_count: NotRequired[int]
    fulfilled_capacity: NotRequired[float]
    ebs_optimized: NotRequired[bool]
    create_date: NotRequired[RFC3339DateTime]
    weight: NotRequired[float]
    priority: NotRequired[int]
