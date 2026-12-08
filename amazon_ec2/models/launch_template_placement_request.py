from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.tenancy_amazon_elastic_compute_cloud_launch_template_version_api import (
    TenancyAmazonElasticComputeCloudLaunchTemplateVersionApiOrStr,
)


class LaunchTemplatePlacementRequest(SdkBaseModel):
    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone for the instance. Either AvailabilityZone or AvailabilityZoneId can be specified, but not
    both"""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The ID of the Availability Zone for the instance. Either AvailabilityZone or AvailabilityZoneId can be specified,
    but not both"""

    affinity: Optional[str] = Field(default=UNSET, alias="Affinity")
    """The affinity setting for an instance on a Dedicated Host."""

    group_name: Optional[str] = Field(default=UNSET, alias="GroupName")
    """The name of the placement group for the instance."""

    host_id: Optional[str] = Field(default=UNSET, alias="HostId")
    """The ID of the Dedicated Host for the instance."""

    tenancy: Optional[TenancyAmazonElasticComputeCloudLaunchTemplateVersionApiOrStr] = Field(
        default=UNSET, alias="Tenancy"
    )
    """The tenancy of the instance. An instance with a tenancy of dedicated runs on single-tenant hardware."""

    spread_domain: Optional[str] = Field(default=UNSET, alias="SpreadDomain")
    """Reserved for future use."""

    host_resource_group_arn: Optional[str] = Field(default=UNSET, alias="HostResourceGroupArn")
    """The ARN of the host resource group in which to launch the instances. If you specify a host resource group ARN,
    omit the Tenancy parameter or set it to host."""

    partition_number: Optional[int] = Field(default=UNSET, alias="PartitionNumber")
    """The number of the partition the instance should launch in. Valid only if the placement group strategy is set to
    partition."""

    group_id: Optional[str] = Field(default=UNSET, alias="GroupId")
    """The Group Id of a placement group. You must specify the Placement Group Group Id to launch an instance in a
    shared placement group."""


class LaunchTemplatePlacementRequestDict(TypedDict):
    availability_zone: NotRequired[str]
    availability_zone_id: NotRequired[str]
    affinity: NotRequired[str]
    group_name: NotRequired[str]
    host_id: NotRequired[str]
    tenancy: NotRequired[TenancyAmazonElasticComputeCloudLaunchTemplateVersionApiOrStr]
    spread_domain: NotRequired[str]
    host_resource_group_arn: NotRequired[str]
    partition_number: NotRequired[int]
    group_id: NotRequired[str]
