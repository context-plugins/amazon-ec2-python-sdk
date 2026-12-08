from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.allocation_strategy import AllocationStrategyOrStr
from .enums.instance_interruption_behavior import InstanceInterruptionBehaviorOrStr
from .fleet_spot_maintenance_strategies_request import (
    FleetSpotMaintenanceStrategiesRequest,
    FleetSpotMaintenanceStrategiesRequestDict,
)


class SpotOptionsRequest(SdkBaseModel):
    allocation_strategy: Optional[AllocationStrategyOrStr] = Field(default=UNSET, alias="AllocationStrategy")
    """The strategy that determines how to allocate the target Spot Instance capacity across the Spot Instance pools
    specified by the EC2 Fleet launch configuration. For more information, see Allocation strategies for Spot Instances
    in the Amazon EC2 User Guide. price-capacity-optimized (recommended) EC2 Fleet identifies the pools with the highest
    capacity availability for the number of instances that are launching. This means that we will request Spot Instances
    from the pools that we believe have the lowest chance of interruption in the near term. EC2 Fleet then requests Spot
    Instances from the lowe"""

    maintenance_strategies: Optional[FleetSpotMaintenanceStrategiesRequest] = Field(
        default=UNSET, alias="MaintenanceStrategies"
    )
    instance_interruption_behavior: Optional[InstanceInterruptionBehaviorOrStr] = Field(
        default=UNSET, alias="InstanceInterruptionBehavior"
    )
    """The behavior when a Spot Instance is interrupted. Default: terminate"""

    instance_pools_to_use_count: Optional[int] = Field(default=UNSET, alias="InstancePoolsToUseCount")
    """The number of Spot pools across which to allocate your target Spot capacity. Supported only when Spot
    AllocationStrategy is set to lowest-price. EC2 Fleet selects the cheapest Spot pools and evenly allocates your
    target Spot capacity across the number of Spot pools that you specify. Note that EC2 Fleet attempts to draw Spot
    Instances from the number of pools that you specify on a best effort basis. If a pool runs out of Spot capacity
    before fulfilling your target capacity, EC2 Fleet will continue to fulfill your request by drawing from the next
    cheapest pool. To ensure that your target capacit"""

    single_instance_type: Optional[bool] = Field(default=UNSET, alias="SingleInstanceType")
    """Indicates that the fleet uses a single instance type to launch all Spot Instances in the fleet. Supported only
    for fleets of type instant."""

    single_availability_zone: Optional[bool] = Field(default=UNSET, alias="SingleAvailabilityZone")
    """Indicates that the fleet launches all Spot Instances into a single Availability Zone. Supported only for fleets
    of type instant."""

    min_target_capacity: Optional[int] = Field(default=UNSET, alias="MinTargetCapacity")
    """The minimum target capacity for Spot Instances in the fleet. If this minimum capacity isn't reached, no instances
    are launched. Constraints: Maximum value of 1000. Supported only for fleets of type instant. At least one of the
    following must be specified: SingleAvailabilityZone | SingleInstanceType"""

    max_total_price: Optional[str] = Field(default=UNSET, alias="MaxTotalPrice")
    """The maximum amount per hour for Spot Instances that you're willing to pay. We do not recommend using this
    parameter because it can lead to increased interruptions. If you do not specify this parameter, you will pay the
    current Spot price. If you specify a maximum price, your Spot Instances will be interrupted more frequently than if
    you do not specify this parameter. If your fleet includes T instances that are configured as unlimited, and if their
    average CPU usage exceeds the baseline utilization, you will incur a charge for surplus credits. The MaxTotalPrice
    does not account for surplus cred"""


class SpotOptionsRequestDict(TypedDict):
    allocation_strategy: NotRequired[AllocationStrategyOrStr]
    maintenance_strategies: NotRequired[FleetSpotMaintenanceStrategiesRequestDict]
    instance_interruption_behavior: NotRequired[InstanceInterruptionBehaviorOrStr]
    instance_pools_to_use_count: NotRequired[int]
    single_instance_type: NotRequired[bool]
    single_availability_zone: NotRequired[bool]
    min_target_capacity: NotRequired[int]
    max_total_price: NotRequired[str]
