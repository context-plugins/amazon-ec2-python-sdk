from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.instance_type_variant_zyktke import InstanceTypeVariantZyktkeOrStr
from .instance_requirements import InstanceRequirements, InstanceRequirementsDict


class LaunchTemplateOverrides(SdkBaseModel):
    instance_type: Optional[InstanceTypeVariantZyktkeOrStr] = Field(default=UNSET, alias="InstanceType")
    """The instance type."""

    spot_price: Optional[str] = Field(default=UNSET, alias="SpotPrice")
    """The maximum price per unit hour that you are willing to pay for a Spot Instance. We do not recommend using this
    parameter because it can lead to increased interruptions. If you do not specify this parameter, you will pay the
    current Spot price. If you specify a maximum price, your instances will be interrupted more frequently than if you
    do not specify this parameter."""

    subnet_id: Optional[str] = Field(default=UNSET, alias="SubnetId")
    """The ID of the subnet in which to launch the instances."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone in which to launch the instances. For example, us-east-2a. Either AvailabilityZone or
    AvailabilityZoneId must be specified in the request, but not both."""

    weighted_capacity: Optional[float] = Field(default=UNSET, alias="WeightedCapacity")
    """The number of units provided by the specified instance type. These are the same units that you chose to set the
    target capacity in terms of instances, or a performance characteristic such as vCPUs, memory, or I/O. If the target
    capacity divided by this value is not a whole number, Amazon EC2 rounds the number of instances to the next whole
    number. If this value is not specified, the default is 1. When specifying weights, the price used in the lowestPrice
    and priceCapacityOptimized allocation strategies is per unit hour (where the instance price is divided by the
    specified weight). However, if"""

    priority: Optional[float] = Field(default=UNSET, alias="Priority")
    """The priority for the launch template override. The highest priority is launched first. If
    OnDemandAllocationStrategy is set to prioritized, Spot Fleet uses priority to determine which launch template
    override to use first in fulfilling On-Demand capacity. If the Spot AllocationStrategy is set to
    capacityOptimizedPrioritized, Spot Fleet uses priority on a best-effort basis to determine which launch template
    override to use in fulfilling Spot capacity, but optimizes for capacity first. Valid values are whole numbers
    starting at 0. The lower the number, the higher the priority. If no number is se"""

    instance_requirements: Optional[InstanceRequirements] = Field(default=UNSET, alias="InstanceRequirements")
    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The ID of the Availability Zone in which to launch the instances. For example, use2-az1. Either AvailabilityZone
    or AvailabilityZoneId must be specified in the request, but not both."""


class LaunchTemplateOverridesDict(TypedDict):
    instance_type: NotRequired[InstanceTypeVariantZyktkeOrStr]
    spot_price: NotRequired[str]
    subnet_id: NotRequired[str]
    availability_zone: NotRequired[str]
    weighted_capacity: NotRequired[float]
    priority: NotRequired[float]
    instance_requirements: NotRequired[InstanceRequirementsDict]
    availability_zone_id: NotRequired[str]
