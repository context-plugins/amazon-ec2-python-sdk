from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .describe_fleet_error import DescribeFleetError, DescribeFleetErrorDict
from .describe_fleets_instances import DescribeFleetsInstances, DescribeFleetsInstancesDict
from .enums.activity_status import ActivityStatusOrStr
from .enums.excess_capacity_termination_policy_fleet_data import ExcessCapacityTerminationPolicyFleetDataOrStr
from .enums.fleet_state import FleetStateOrStr
from .enums.type_fleet_data import TypeFleetDataOrStr
from .fleet_launch_template_config import FleetLaunchTemplateConfig, FleetLaunchTemplateConfigDict
from .on_demand_options import OnDemandOptions, OnDemandOptionsDict
from .reserved_capacity_options import ReservedCapacityOptions, ReservedCapacityOptionsDict
from .spot_options import SpotOptions, SpotOptionsDict
from .tag_model import TagModel, TagModelDict
from .target_capacity_specification import TargetCapacitySpecification, TargetCapacitySpecificationDict


class FleetData(SdkBaseModel):
    activity_status: Optional[ActivityStatusOrStr] = Field(default=UNSET, alias="ActivityStatus")
    """The progress of the EC2 Fleet. For fleets of type instant, the status is fulfilled after all requests are placed,
    regardless of whether target capacity is met (this is the only possible status for instant fleets). For fleets of
    type request or maintain, the status is pending_fulfillment after all requests are placed, fulfilled when the fleet
    size meets or exceeds target capacity, pending_termination while instances are terminating when fleet size is
    decreased, and error if there's an error."""

    create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateTime")
    """The creation date and time of the EC2 Fleet."""

    fleet_id: Optional[str] = Field(default=UNSET, alias="FleetId")
    """The ID of the EC2 Fleet."""

    fleet_state: Optional[FleetStateOrStr] = Field(default=UNSET, alias="FleetState")
    """The state of the EC2 Fleet."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see Ensuring idempotency. Constraints: Maximum 64 ASCII characters"""

    excess_capacity_termination_policy: Optional[ExcessCapacityTerminationPolicyFleetDataOrStr] = Field(
        default=UNSET, alias="ExcessCapacityTerminationPolicy"
    )
    """Indicates whether running instances should be terminated if the target capacity of the EC2 Fleet is decreased
    below the current size of the EC2 Fleet. Supported only for fleets of type maintain."""

    fulfilled_capacity: Optional[float] = Field(default=UNSET, alias="FulfilledCapacity")
    """The number of units fulfilled by this request compared to the set target capacity."""

    fulfilled_on_demand_capacity: Optional[float] = Field(default=UNSET, alias="FulfilledOnDemandCapacity")
    """The number of units fulfilled by this request compared to the set target On-Demand capacity."""

    launch_template_configs: Optional[list[FleetLaunchTemplateConfig]] = Field(
        default=UNSET, alias="LaunchTemplateConfigs"
    )
    """The launch template and overrides."""

    target_capacity_specification: Optional[TargetCapacitySpecification] = Field(
        default=UNSET, alias="TargetCapacitySpecification"
    )
    terminate_instances_with_expiration: Optional[bool] = Field(default=UNSET, alias="TerminateInstancesWithExpiration")
    """Indicates whether running instances should be terminated when the EC2 Fleet expires."""

    type_: Optional[TypeFleetDataOrStr] = Field(default=UNSET, alias="Type")
    """The type of request. Indicates whether the EC2 Fleet only requests the target capacity, or also attempts to
    maintain it. If you request a certain target capacity, EC2 Fleet only places the required requests; it does not
    attempt to replenish instances if capacity is diminished, and it does not submit requests in alternative capacity
    pools if capacity is unavailable. To maintain a certain target capacity, EC2 Fleet places the required requests to
    meet this target capacity. It also automatically replenishes any interrupted Spot Instances. Default: maintain."""

    valid_from: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ValidFrom")
    """The start date and time of the request, in UTC format (for example, YYYY-MM-DDTHH:MM:SSZ). The default is to
    start fulfilling the request immediately."""

    valid_until: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ValidUntil")
    """The end date and time of the request, in UTC format (for example, YYYY-MM-DDTHH:MM:SSZ). At this point, no new
    instance requests are placed or able to fulfill the request. The default end date is 7 days from the current
    date."""

    replace_unhealthy_instances: Optional[bool] = Field(default=UNSET, alias="ReplaceUnhealthyInstances")
    """Indicates whether EC2 Fleet should replace unhealthy Spot Instances. Supported only for fleets of type maintain.
    For more information, see EC2 Fleet health checks in the Amazon EC2 User Guide."""

    spot_options: Optional[SpotOptions] = Field(default=UNSET, alias="SpotOptions")
    on_demand_options: Optional[OnDemandOptions] = Field(default=UNSET, alias="OnDemandOptions")
    reserved_capacity_options: Optional[ReservedCapacityOptions] = Field(default=UNSET, alias="ReservedCapacityOptions")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags for an EC2 Fleet resource."""

    errors: Optional[list[DescribeFleetError]] = Field(default=UNSET, alias="Errors")
    """Information about the instances that could not be launched by the fleet. Valid only when Type is set to
    instant."""

    instances: Optional[list[DescribeFleetsInstances]] = Field(default=UNSET, alias="Instances")
    """Information about the instances that were launched by the fleet. Valid only when Type is set to instant."""

    context: Optional[str] = Field(default=UNSET, alias="Context")
    """Reserved."""


class FleetDataDict(TypedDict):
    activity_status: NotRequired[ActivityStatusOrStr]
    create_time: NotRequired[RFC3339DateTime]
    fleet_id: NotRequired[str]
    fleet_state: NotRequired[FleetStateOrStr]
    client_token: NotRequired[str]
    excess_capacity_termination_policy: NotRequired[ExcessCapacityTerminationPolicyFleetDataOrStr]
    fulfilled_capacity: NotRequired[float]
    fulfilled_on_demand_capacity: NotRequired[float]
    launch_template_configs: NotRequired[list[FleetLaunchTemplateConfigDict]]
    target_capacity_specification: NotRequired[TargetCapacitySpecificationDict]
    terminate_instances_with_expiration: NotRequired[bool]
    type_: NotRequired[TypeFleetDataOrStr]
    valid_from: NotRequired[RFC3339DateTime]
    valid_until: NotRequired[RFC3339DateTime]
    replace_unhealthy_instances: NotRequired[bool]
    spot_options: NotRequired[SpotOptionsDict]
    on_demand_options: NotRequired[OnDemandOptionsDict]
    reserved_capacity_options: NotRequired[ReservedCapacityOptionsDict]
    tags: NotRequired[list[TagModelDict]]
    errors: NotRequired[list[DescribeFleetErrorDict]]
    instances: NotRequired[list[DescribeFleetsInstancesDict]]
    context: NotRequired[str]
