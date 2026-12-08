from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.instance_platform_reservation_fleet_instance_specification import (
    InstancePlatformReservationFleetInstanceSpecificationOrStr,
)
from .enums.instance_type_reservation_fleet_instance_specification import (
    InstanceTypeReservationFleetInstanceSpecificationOrStr,
)


class ReservationFleetInstanceSpecification(SdkBaseModel):
    instance_type: Optional[InstanceTypeReservationFleetInstanceSpecificationOrStr] = Field(
        default=UNSET, alias="InstanceType"
    )
    """The instance type for which the Capacity Reservation Fleet reserves capacity."""

    instance_platform: Optional[InstancePlatformReservationFleetInstanceSpecificationOrStr] = Field(
        default=UNSET, alias="InstancePlatform"
    )
    """The type of operating system for which the Capacity Reservation Fleet reserves capacity."""

    weight: Optional[float] = Field(default=UNSET, alias="Weight")
    """The number of capacity units provided by the specified instance type. This value, together with the total target
    capacity that you specify for the Fleet determine the number of instances for which the Fleet reserves capacity.
    Both values are based on units that make sense for your workload. For more information, see Total target capacity in
    the Amazon EC2 User Guide."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone in which the Capacity Reservation Fleet reserves the capacity. A Capacity Reservation Fleet
    can't span Availability Zones. All instance type specifications that you specify for the Fleet must use the same
    Availability Zone."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The ID of the Availability Zone in which the Capacity Reservation Fleet reserves the capacity. A Capacity
    Reservation Fleet can't span Availability Zones. All instance type specifications that you specify for the Fleet
    must use the same Availability Zone."""

    ebs_optimized: Optional[bool] = Field(default=UNSET, alias="EbsOptimized")
    """Indicates whether the Capacity Reservation Fleet supports EBS-optimized instances types. This optimization
    provides dedicated throughput to Amazon EBS and an optimized configuration stack to provide optimal I/O performance.
    This optimization isn't available with all instance types. Additional usage charges apply when using EBS-optimized
    instance types."""

    priority: Optional[int] = Field(default=UNSET, alias="Priority")
    """The priority to assign to the instance type. This value is used to determine which of the instance types
    specified for the Fleet should be prioritized for use. A lower value indicates a high priority. For more
    information, see Instance type priority in the Amazon EC2 User Guide."""


class ReservationFleetInstanceSpecificationDict(TypedDict):
    instance_type: NotRequired[InstanceTypeReservationFleetInstanceSpecificationOrStr]
    instance_platform: NotRequired[InstancePlatformReservationFleetInstanceSpecificationOrStr]
    weight: NotRequired[float]
    availability_zone: NotRequired[str]
    availability_zone_id: NotRequired[str]
    ebs_optimized: NotRequired[bool]
    priority: NotRequired[int]
