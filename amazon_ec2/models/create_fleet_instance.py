from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.instance_type_variant_zyktke import InstanceTypeVariantZyktkeOrStr
from .enums.lifecycle_variant_nealkj import LifecycleVariantNealkjOrStr
from .enums.platform_amazon_elastic_compute_cloud_fleet_api import PlatformAmazonElasticComputeCloudFleetApiOrStr
from .launch_template_and_overrides_response import (
    LaunchTemplateAndOverridesResponse,
    LaunchTemplateAndOverridesResponseDict,
)


class CreateFleetInstance(SdkBaseModel):
    launch_template_and_overrides: Optional[LaunchTemplateAndOverridesResponse] = Field(
        default=UNSET, alias="LaunchTemplateAndOverrides"
    )
    lifecycle: Optional[LifecycleVariantNealkjOrStr] = Field(default=UNSET, alias="Lifecycle")
    """Indicates if the instance that was launched is a Spot, On-Demand, Capacity Block for ML, or interruptible
    Capacity Reservation instance."""

    instance_ids: Optional[list[str]] = Field(default=UNSET, alias="InstanceIds")
    """The IDs of the instances."""

    instance_type: Optional[InstanceTypeVariantZyktkeOrStr] = Field(default=UNSET, alias="InstanceType")
    """The instance type."""

    platform: Optional[PlatformAmazonElasticComputeCloudFleetApiOrStr] = Field(default=UNSET, alias="Platform")
    """The value is windows for Windows instances in an EC2 Fleet. Otherwise, the value is blank."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The ID of the Availability Zone in which the instance was launched. For example, use2-az1. Supported only for
    fleets of type instant."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The name of the Availability Zone in which the instance was launched. For example, us-east-2a. Supported only for
    fleets of type instant."""

    subnet_id: Optional[str] = Field(default=UNSET, alias="SubnetId")
    """The ID of the subnet in which the instance was launched. Supported only for fleets of type instant."""


class CreateFleetInstanceDict(TypedDict):
    launch_template_and_overrides: NotRequired[LaunchTemplateAndOverridesResponseDict]
    lifecycle: NotRequired[LifecycleVariantNealkjOrStr]
    instance_ids: NotRequired[list[str]]
    instance_type: NotRequired[InstanceTypeVariantZyktkeOrStr]
    platform: NotRequired[PlatformAmazonElasticComputeCloudFleetApiOrStr]
    availability_zone_id: NotRequired[str]
    availability_zone: NotRequired[str]
    subnet_id: NotRequired[str]
