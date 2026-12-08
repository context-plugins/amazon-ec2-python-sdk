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


class DescribeFleetsInstances(SdkBaseModel):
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


class DescribeFleetsInstancesDict(TypedDict):
    launch_template_and_overrides: NotRequired[LaunchTemplateAndOverridesResponseDict]
    lifecycle: NotRequired[LifecycleVariantNealkjOrStr]
    instance_ids: NotRequired[list[str]]
    instance_type: NotRequired[InstanceTypeVariantZyktkeOrStr]
    platform: NotRequired[PlatformAmazonElasticComputeCloudFleetApiOrStr]
