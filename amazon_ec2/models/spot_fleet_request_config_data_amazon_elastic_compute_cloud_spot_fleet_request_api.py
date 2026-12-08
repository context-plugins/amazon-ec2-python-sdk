from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.allocation_strategy_amazon_elastic_compute_cloud_operations_api import (
    AllocationStrategyAmazonElasticComputeCloudOperationsApiOrStr,
)
from .enums.excess_capacity_termination_policy_amazon_elastic_compute_cloud_operations_api import (
    ExcessCapacityTerminationPolicyAmazonElasticComputeCloudOperationsApiOrStr,
)
from .enums.instance_interruption_behavior_amazon_elastic_compute_cloud_launch_template_version_api import (
    InstanceInterruptionBehaviorAmazonElasticComputeCloudLaunchTemplateVersionApiOrStr,
)
from .enums.on_demand_allocation_strategy import OnDemandAllocationStrategyOrStr
from .enums.target_capacity_unit_type_spot_fleet_request_config_data import (
    TargetCapacityUnitTypeSpotFleetRequestConfigDataOrStr,
)
from .enums.type_spot_fleet_request_config_data import TypeSpotFleetRequestConfigDataOrStr
from .launch_template_config import LaunchTemplateConfig, LaunchTemplateConfigDict
from .load_balancers_config import LoadBalancersConfig, LoadBalancersConfigDict
from .spot_fleet_launch_specification import SpotFleetLaunchSpecification, SpotFleetLaunchSpecificationDict
from .spot_maintenance_strategies import SpotMaintenanceStrategies, SpotMaintenanceStrategiesDict
from .tag_specification_amazon_elastic_compute_cloud_flow_log_api import (
    TagSpecificationAmazonElasticComputeCloudFlowLogApi,
    TagSpecificationAmazonElasticComputeCloudFlowLogApiDict,
)


class SpotFleetRequestConfigDataAmazonElasticComputeCloudSpotFleetRequestApi(SdkBaseModel):
    allocation_strategy: Optional[AllocationStrategyAmazonElasticComputeCloudOperationsApiOrStr] = Field(
        default=UNSET, alias="AllocationStrategy"
    )
    """The strategy that determines how to allocate the target Spot Instance capacity across the Spot Instance pools
    specified by the Spot Fleet launch configuration. For more information, see Allocation strategies for Spot Instances
    in the Amazon EC2 User Guide. priceCapacityOptimized (recommended) Spot Fleet identifies the pools with the highest
    capacity availability for the number of instances that are launching. This means that we will request Spot Instances
    from the pools that we believe have the lowest chance of interruption in the near term. Spot Fleet then requests
    Spot Instances from the low"""

    on_demand_allocation_strategy: Optional[OnDemandAllocationStrategyOrStr] = Field(
        default=UNSET, alias="OnDemandAllocationStrategy"
    )
    """The order of the launch template overrides to use in fulfilling On-Demand capacity. If you specify lowestPrice,
    Spot Fleet uses price to determine the order, launching the lowest price first. If you specify prioritized, Spot
    Fleet uses the priority that you assign to each Spot Fleet launch template override, launching the highest priority
    first. If you do not specify a value, Spot Fleet defaults to lowestPrice."""

    spot_maintenance_strategies: Optional[SpotMaintenanceStrategies] = Field(
        default=UNSET, alias="SpotMaintenanceStrategies"
    )
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of your listings. This helps to
    avoid duplicate listings. For more information, see Ensuring Idempotency."""

    excess_capacity_termination_policy: Optional[
        ExcessCapacityTerminationPolicyAmazonElasticComputeCloudOperationsApiOrStr
    ] = Field(default=UNSET, alias="ExcessCapacityTerminationPolicy")
    """Indicates whether running instances should be terminated if you decrease the target capacity of the Spot Fleet
    request below the current size of the Spot Fleet. Supported only for fleets of type maintain."""

    fulfilled_capacity: Optional[float] = Field(default=UNSET, alias="FulfilledCapacity")
    """The number of units fulfilled by this request compared to the set target capacity. You cannot set this value."""

    on_demand_fulfilled_capacity: Optional[float] = Field(default=UNSET, alias="OnDemandFulfilledCapacity")
    """The number of On-Demand units fulfilled by this request compared to the set target On-Demand capacity."""

    iam_fleet_role: str = Field(alias="IamFleetRole")
    """The Amazon Resource Name (ARN) of an Identity and Access Management (IAM) role that grants the Spot Fleet the
    permission to request, launch, terminate, and tag instances on your behalf. For more information, see Spot Fleet
    prerequisites in the Amazon EC2 User Guide. Spot Fleet can terminate Spot Instances on your behalf when you cancel
    its Spot Fleet request using CancelSpotFleetRequests or when the Spot Fleet request expires, if you set
    TerminateInstancesWithExpiration."""

    launch_specifications: Optional[list[SpotFleetLaunchSpecification]] = Field(
        default=UNSET, alias="LaunchSpecifications"
    )
    """The launch specifications for the Spot Fleet request. If you specify LaunchSpecifications, you can't specify
    LaunchTemplateConfigs. If you include On-Demand capacity in your request, you must use LaunchTemplateConfigs. If an
    AMI specified in a launch specification is deregistered or disabled, no new instances can be launched from the AMI.
    For fleets of type maintain, the target capacity will not be maintained."""

    launch_template_configs: Optional[list[LaunchTemplateConfig]] = Field(default=UNSET, alias="LaunchTemplateConfigs")
    """The launch template and overrides. If you specify LaunchTemplateConfigs, you can't specify LaunchSpecifications.
    If you include On-Demand capacity in your request, you must use LaunchTemplateConfigs."""

    spot_price: Optional[str] = Field(default=UNSET, alias="SpotPrice")
    """The maximum price per unit hour that you are willing to pay for a Spot Instance. We do not recommend using this
    parameter because it can lead to increased interruptions. If you do not specify this parameter, you will pay the
    current Spot price. If you specify a maximum price, your instances will be interrupted more frequently than if you
    do not specify this parameter."""

    target_capacity: int = Field(alias="TargetCapacity")
    """The number of units to request for the Spot Fleet. You can choose to set the target capacity in terms of
    instances or a performance characteristic that is important to your application workload, such as vCPUs, memory, or
    I/O. If the request type is maintain, you can specify a target capacity of 0 and add capacity later."""

    on_demand_target_capacity: Optional[int] = Field(default=UNSET, alias="OnDemandTargetCapacity")
    """The number of On-Demand units to request. You can choose to set the target capacity in terms of instances or a
    performance characteristic that is important to your application workload, such as vCPUs, memory, or I/O. If the
    request type is maintain, you can specify a target capacity of 0 and add capacity later."""

    on_demand_max_total_price: Optional[str] = Field(default=UNSET, alias="OnDemandMaxTotalPrice")
    """The maximum amount per hour for On-Demand Instances that you're willing to pay. You can use the
    onDemandMaxTotalPrice parameter, the spotMaxTotalPrice parameter, or both parameters to ensure that your fleet cost
    does not exceed your budget. If you set a maximum price per hour for the On-Demand Instances and Spot Instances in
    your request, Spot Fleet will launch instances until it reaches the maximum amount you're willing to pay. When the
    maximum amount you're willing to pay is reached, the fleet stops launching instances even if it hasn’t met the
    target capacity. If your fleet includes T insta"""

    spot_max_total_price: Optional[str] = Field(default=UNSET, alias="SpotMaxTotalPrice")
    """The maximum amount per hour for Spot Instances that you're willing to pay. You can use the spotMaxTotalPrice
    parameter, the onDemandMaxTotalPrice parameter, or both parameters to ensure that your fleet cost does not exceed
    your budget. If you set a maximum price per hour for the On-Demand Instances and Spot Instances in your request,
    Spot Fleet will launch instances until it reaches the maximum amount you're willing to pay. When the maximum amount
    you're willing to pay is reached, the fleet stops launching instances even if it hasn’t met the target capacity. If
    your fleet includes T instances"""

    terminate_instances_with_expiration: Optional[bool] = Field(default=UNSET, alias="TerminateInstancesWithExpiration")
    """Indicates whether running Spot Instances are terminated when the Spot Fleet request expires."""

    type_: Optional[TypeSpotFleetRequestConfigDataOrStr] = Field(default=UNSET, alias="Type")
    """The type of request. Indicates whether the Spot Fleet only requests the target capacity or also attempts to
    maintain it. When this value is request, the Spot Fleet only places the required requests. It does not attempt to
    replenish Spot Instances if capacity is diminished, nor does it submit requests in alternative Spot pools if
    capacity is not available. When this value is maintain, the Spot Fleet maintains the target capacity. The Spot Fleet
    places the required requests to meet capacity and automatically replenishes any interrupted instances. Default:
    maintain. instant is listed but is not u"""

    valid_from: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ValidFrom")
    """The start date and time of the request, in UTC format (YYYY-MM-DDTHH:MM:SSZ). By default, Amazon EC2 starts
    fulfilling the request immediately."""

    valid_until: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ValidUntil")
    """The end date and time of the request, in UTC format (YYYY-MM-DDTHH:MM:SSZ). After the end date and time, no new
    Spot Instance requests are placed or able to fulfill the request. If no value is specified, the Spot Fleet request
    remains until you cancel it."""

    replace_unhealthy_instances: Optional[bool] = Field(default=UNSET, alias="ReplaceUnhealthyInstances")
    """Indicates whether Spot Fleet should replace unhealthy instances."""

    instance_interruption_behavior: Optional[
        InstanceInterruptionBehaviorAmazonElasticComputeCloudLaunchTemplateVersionApiOrStr
    ] = Field(default=UNSET, alias="InstanceInterruptionBehavior")
    """The behavior when a Spot Instance is interrupted. The default is terminate."""

    load_balancers_config: Optional[LoadBalancersConfig] = Field(default=UNSET, alias="LoadBalancersConfig")
    instance_pools_to_use_count: Optional[int] = Field(default=UNSET, alias="InstancePoolsToUseCount")
    """The number of Spot pools across which to allocate your target Spot capacity. Valid only when Spot
    AllocationStrategy is set to lowest-price. Spot Fleet selects the cheapest Spot pools and evenly allocates your
    target Spot capacity across the number of Spot pools that you specify. Note that Spot Fleet attempts to draw Spot
    Instances from the number of pools that you specify on a best effort basis. If a pool runs out of Spot capacity
    before fulfilling your target capacity, Spot Fleet will continue to fulfill your request by drawing from the next
    cheapest pool. To ensure that your target capacity"""

    context: Optional[str] = Field(default=UNSET, alias="Context")
    """Reserved."""

    target_capacity_unit_type: Optional[TargetCapacityUnitTypeSpotFleetRequestConfigDataOrStr] = Field(
        default=UNSET, alias="TargetCapacityUnitType"
    )
    """The unit for the target capacity. You can specify this parameter only when using attribute-based instance type
    selection. Default: units (the number of instances)"""

    tag_specifications: Optional[list[TagSpecificationAmazonElasticComputeCloudFlowLogApi]] = Field(
        default=UNSET, alias="TagSpecifications"
    )
    """The key-value pair for tagging the Spot Fleet request on creation. The value for ResourceType must be
    spot-fleet-request, otherwise the Spot Fleet request fails. To tag instances at launch, specify the tags in the
    launch template (valid only if you use LaunchTemplateConfigs) or in the SpotFleetTagSpecification (valid only if you
    use LaunchSpecifications). For information about tagging after launch, see Tag your resources."""


class SpotFleetRequestConfigDataAmazonElasticComputeCloudSpotFleetRequestApiDict(TypedDict):
    allocation_strategy: NotRequired[AllocationStrategyAmazonElasticComputeCloudOperationsApiOrStr]
    on_demand_allocation_strategy: NotRequired[OnDemandAllocationStrategyOrStr]
    spot_maintenance_strategies: NotRequired[SpotMaintenanceStrategiesDict]
    client_token: NotRequired[str]
    excess_capacity_termination_policy: NotRequired[
        ExcessCapacityTerminationPolicyAmazonElasticComputeCloudOperationsApiOrStr
    ]
    fulfilled_capacity: NotRequired[float]
    on_demand_fulfilled_capacity: NotRequired[float]
    iam_fleet_role: str
    launch_specifications: NotRequired[list[SpotFleetLaunchSpecificationDict]]
    launch_template_configs: NotRequired[list[LaunchTemplateConfigDict]]
    spot_price: NotRequired[str]
    target_capacity: int
    on_demand_target_capacity: NotRequired[int]
    on_demand_max_total_price: NotRequired[str]
    spot_max_total_price: NotRequired[str]
    terminate_instances_with_expiration: NotRequired[bool]
    type_: NotRequired[TypeSpotFleetRequestConfigDataOrStr]
    valid_from: NotRequired[RFC3339DateTime]
    valid_until: NotRequired[RFC3339DateTime]
    replace_unhealthy_instances: NotRequired[bool]
    instance_interruption_behavior: NotRequired[
        InstanceInterruptionBehaviorAmazonElasticComputeCloudLaunchTemplateVersionApiOrStr
    ]
    load_balancers_config: NotRequired[LoadBalancersConfigDict]
    instance_pools_to_use_count: NotRequired[int]
    context: NotRequired[str]
    target_capacity_unit_type: NotRequired[TargetCapacityUnitTypeSpotFleetRequestConfigDataOrStr]
    tag_specifications: NotRequired[list[TagSpecificationAmazonElasticComputeCloudFlowLogApiDict]]
