from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.tenancy_amazon_elastic_compute_cloud_fleet_api import TenancyAmazonElasticComputeCloudFleetApiOrStr


class Placement(SdkBaseModel):
    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The ID of the Availability Zone of the instance. On input, you can specify AvailabilityZone or
    AvailabilityZoneId, but not both. If you specify neither one, Amazon EC2 automatically selects an Availability Zone
    for you. This parameter is not supported for CreateFleet."""

    affinity: Optional[str] = Field(default=UNSET, alias="Affinity")
    """The affinity setting for the instance on the Dedicated Host. This parameter is not supported for CreateFleet or
    ImportInstance."""

    group_name: Optional[str] = Field(default=UNSET, alias="GroupName")
    """The name of the placement group that the instance is in. On input, you can specify GroupId or GroupName, but not
    both."""

    partition_number: Optional[int] = Field(default=UNSET, alias="PartitionNumber")
    """The number of the partition that the instance is in. Valid only if the placement group strategy is set to
    partition. This parameter is not supported for CreateFleet."""

    host_id: Optional[str] = Field(default=UNSET, alias="HostId")
    """The ID of the Dedicated Host on which the instance resides. This parameter is not supported for CreateFleet or
    ImportInstance."""

    tenancy: Optional[TenancyAmazonElasticComputeCloudFleetApiOrStr] = Field(default=UNSET, alias="Tenancy")
    """The tenancy of the instance. An instance with a tenancy of dedicated runs on single-tenant hardware. This
    parameter is not supported for CreateFleet. The host tenancy is not supported for ImportInstance or for T3 instances
    that are configured for the unlimited CPU credit option."""

    spread_domain: Optional[str] = Field(default=UNSET, alias="SpreadDomain")
    """Reserved for future use."""

    host_resource_group_arn: Optional[str] = Field(default=UNSET, alias="HostResourceGroupArn")
    """The ARN of the host resource group in which to launch the instances. On input, if you specify this parameter,
    either omit the Tenancy parameter or set it to host. This parameter is not supported for CreateFleet."""

    group_id: Optional[str] = Field(default=UNSET, alias="GroupId")
    """The ID of the placement group that the instance is in. On input, you can specify GroupId or GroupName, but not
    both."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone of the instance. On input, you can specify AvailabilityZone or AvailabilityZoneId, but not
    both. If you specify neither one, Amazon EC2 automatically selects an Availability Zone for you. This parameter is
    not supported for CreateFleet."""


class PlacementDict(TypedDict):
    availability_zone_id: NotRequired[str]
    affinity: NotRequired[str]
    group_name: NotRequired[str]
    partition_number: NotRequired[int]
    host_id: NotRequired[str]
    tenancy: NotRequired[TenancyAmazonElasticComputeCloudFleetApiOrStr]
    spread_domain: NotRequired[str]
    host_resource_group_arn: NotRequired[str]
    group_id: NotRequired[str]
    availability_zone: NotRequired[str]
