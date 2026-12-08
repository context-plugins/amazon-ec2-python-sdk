from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.excess_capacity_termination_policy import ExcessCapacityTerminationPolicyOrStr
from .enums.type_amazon_elastic_compute_cloud_fleet_api import TypeAmazonElasticComputeCloudFleetApiOrStr
from .fleet_launch_template_config_request import FleetLaunchTemplateConfigRequest, FleetLaunchTemplateConfigRequestDict
from .on_demand_options_request import OnDemandOptionsRequest, OnDemandOptionsRequestDict
from .reserved_capacity_options_request import ReservedCapacityOptionsRequest, ReservedCapacityOptionsRequestDict
from .spot_options_request import SpotOptionsRequest, SpotOptionsRequestDict
from .tag_specification import TagSpecification, TagSpecificationDict
from .target_capacity_specification_request import (
    TargetCapacitySpecificationRequest,
    TargetCapacitySpecificationRequestDict,
)


class ActionCreateFleetRequest(SdkBaseModel):
    action: Literal["CreateFleet"] = Field(default="CreateFleet", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you do not
    specify a client token, a randomly generated token is used for the request to ensure idempotency. For more
    information, see Ensuring idempotency."""

    spot_options: Optional[SpotOptionsRequest] = Field(default=UNSET, alias="SpotOptions")
    on_demand_options: Optional[OnDemandOptionsRequest] = Field(default=UNSET, alias="OnDemandOptions")
    reserved_capacity_options: Optional[ReservedCapacityOptionsRequest] = Field(
        default=UNSET, alias="ReservedCapacityOptions"
    )
    excess_capacity_termination_policy: Optional[ExcessCapacityTerminationPolicyOrStr] = Field(
        default=UNSET, alias="ExcessCapacityTerminationPolicy"
    )
    """Indicates whether running instances should be terminated if the total target capacity of the EC2 Fleet is
    decreased below the current size of the EC2 Fleet. Supported only for fleets of type maintain."""

    launch_template_configs: list[FleetLaunchTemplateConfigRequest] = Field(alias="LaunchTemplateConfigs")
    """The configuration for the EC2 Fleet."""

    target_capacity_specification: TargetCapacitySpecificationRequest = Field(alias="TargetCapacitySpecification")
    terminate_instances_with_expiration: Optional[bool] = Field(default=UNSET, alias="TerminateInstancesWithExpiration")
    """Indicates whether running instances should be terminated when the EC2 Fleet expires."""

    type_: Optional[TypeAmazonElasticComputeCloudFleetApiOrStr] = Field(default=UNSET, alias="Type")
    """The fleet type. The default value is maintain. maintain - The EC2 Fleet places an asynchronous request for your
    desired capacity, and continues to maintain your desired Spot capacity by replenishing interrupted Spot Instances.
    request - The EC2 Fleet places an asynchronous one-time request for your desired capacity, but does submit Spot
    requests in alternative capacity pools if Spot capacity is unavailable, and does not maintain Spot capacity if Spot
    Instances are interrupted. instant - The EC2 Fleet places a synchronous one-time request for your desired capacity,
    and returns errors for any in"""

    valid_from: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ValidFrom")
    """The start date and time of the request, in UTC format (for example, YYYY-MM-DDTHH:MM:SSZ). The default is to
    start fulfilling the request immediately."""

    valid_until: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ValidUntil")
    """The end date and time of the request, in UTC format (for example, YYYY-MM-DDTHH:MM:SSZ). At this point, no new
    EC2 Fleet requests are placed or able to fulfill the request. If no value is specified, the request remains until
    you cancel it."""

    replace_unhealthy_instances: Optional[bool] = Field(default=UNSET, alias="ReplaceUnhealthyInstances")
    """Indicates whether EC2 Fleet should replace unhealthy Spot Instances. Supported only for fleets of type maintain.
    For more information, see EC2 Fleet health checks in the Amazon EC2 User Guide."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The key-value pair for tagging the EC2 Fleet request on creation. For more information, see Tag your resources.
    If the fleet type is instant, specify a resource type of fleet to tag the fleet, instance to tag the instances at
    launch, volume to tag the volumes at launch, or network-interface to tag the network interfaces at launch. If the
    fleet type is maintain or request, specify a resource type of fleet to tag the fleet. You cannot specify a resource
    type of instance, volume, or network-interface. To tag instances at launch, specify the tags in a launch
    template."""

    context: Optional[str] = Field(default=UNSET, alias="Context")
    """Reserved."""


class ActionCreateFleetRequestDict(TypedDict):
    action: Literal["CreateFleet"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    client_token: NotRequired[str]
    spot_options: NotRequired[SpotOptionsRequestDict]
    on_demand_options: NotRequired[OnDemandOptionsRequestDict]
    reserved_capacity_options: NotRequired[ReservedCapacityOptionsRequestDict]
    excess_capacity_termination_policy: NotRequired[ExcessCapacityTerminationPolicyOrStr]
    launch_template_configs: list[FleetLaunchTemplateConfigRequestDict]
    target_capacity_specification: TargetCapacitySpecificationRequestDict
    terminate_instances_with_expiration: NotRequired[bool]
    type_: NotRequired[TypeAmazonElasticComputeCloudFleetApiOrStr]
    valid_from: NotRequired[RFC3339DateTime]
    valid_until: NotRequired[RFC3339DateTime]
    replace_unhealthy_instances: NotRequired[bool]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    context: NotRequired[str]
