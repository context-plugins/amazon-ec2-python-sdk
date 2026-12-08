from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_reservation_options_request import (
    CapacityReservationOptionsRequest,
    CapacityReservationOptionsRequestDict,
)
from .enums.allocation_strategy_prioritized import AllocationStrategyPrioritizedOrStr


class OnDemandOptionsRequest(SdkBaseModel):
    allocation_strategy: Optional[AllocationStrategyPrioritizedOrStr] = Field(default=UNSET, alias="AllocationStrategy")
    """The strategy that determines the order of the launch template overrides to use in fulfilling On-Demand capacity.
    lowest-price - EC2 Fleet uses price to determine the order, launching the lowest price first. prioritized - EC2
    Fleet uses the priority that you assigned to each launch template override, launching the highest priority first.
    Default: lowest-price"""

    capacity_reservation_options: Optional[CapacityReservationOptionsRequest] = Field(
        default=UNSET, alias="CapacityReservationOptions"
    )
    single_instance_type: Optional[bool] = Field(default=UNSET, alias="SingleInstanceType")
    """Indicates that the fleet uses a single instance type to launch all On-Demand Instances in the fleet. Supported
    only for fleets of type instant."""

    single_availability_zone: Optional[bool] = Field(default=UNSET, alias="SingleAvailabilityZone")
    """Indicates that the fleet launches all On-Demand Instances into a single Availability Zone. Supported only for
    fleets of type instant."""

    min_target_capacity: Optional[int] = Field(default=UNSET, alias="MinTargetCapacity")
    """The minimum target capacity for On-Demand Instances in the fleet. If this minimum capacity isn't reached, no
    instances are launched. Constraints: Maximum value of 1000. Supported only for fleets of type instant. At least one
    of the following must be specified: SingleAvailabilityZone | SingleInstanceType"""

    max_total_price: Optional[str] = Field(default=UNSET, alias="MaxTotalPrice")
    """The maximum amount per hour for On-Demand Instances that you're willing to pay. If your fleet includes T
    instances that are configured as unlimited, and if their average CPU usage exceeds the baseline utilization, you
    will incur a charge for surplus credits. The MaxTotalPrice does not account for surplus credits, and, if you use
    surplus credits, your final cost might be higher than what you specified for MaxTotalPrice. For more information,
    see Surplus credits can incur charges in the Amazon EC2 User Guide."""


class OnDemandOptionsRequestDict(TypedDict):
    allocation_strategy: NotRequired[AllocationStrategyPrioritizedOrStr]
    capacity_reservation_options: NotRequired[CapacityReservationOptionsRequestDict]
    single_instance_type: NotRequired[bool]
    single_availability_zone: NotRequired[bool]
    min_target_capacity: NotRequired[int]
    max_total_price: NotRequired[str]
