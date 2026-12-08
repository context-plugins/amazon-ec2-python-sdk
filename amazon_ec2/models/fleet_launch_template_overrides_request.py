from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.instance_type_amazon_elastic_compute_cloud_fleet_api import (
    InstanceTypeAmazonElasticComputeCloudFleetApiOrStr,
)
from .fleet_block_device_mapping_request import FleetBlockDeviceMappingRequest, FleetBlockDeviceMappingRequestDict
from .fleet_iam_instance_profile_specification_request import (
    FleetIamInstanceProfileSpecificationRequest,
    FleetIamInstanceProfileSpecificationRequestDict,
)
from .fleet_instance_metadata_options_request import (
    FleetInstanceMetadataOptionsRequest,
    FleetInstanceMetadataOptionsRequestDict,
)
from .instance_requirements_request import InstanceRequirementsRequest, InstanceRequirementsRequestDict
from .placement import Placement, PlacementDict


class FleetLaunchTemplateOverridesRequest(SdkBaseModel):
    instance_type: Optional[InstanceTypeAmazonElasticComputeCloudFleetApiOrStr] = Field(
        default=UNSET, alias="InstanceType"
    )
    """The instance type. mac1.metal is not supported as a launch template override. If you specify InstanceType, you
    can't specify InstanceRequirements."""

    max_price: Optional[str] = Field(default=UNSET, alias="MaxPrice")
    """The maximum price per unit hour that you are willing to pay for a Spot Instance. We do not recommend using this
    parameter because it can lead to increased interruptions. If you do not specify this parameter, you will pay the
    current Spot price. If you specify a maximum price, your instances will be interrupted more frequently than if you
    do not specify this parameter. If you specify a maximum price, it must be more than USD $0.001. Specifying a value
    below USD $0.001 will result in an InvalidParameterValue error message."""

    subnet_id: Optional[str] = Field(default=UNSET, alias="SubnetId")
    """The IDs of the subnets in which to launch the instances. Separate multiple subnet IDs using commas (for example,
    subnet-1234abcdeexample1, subnet-0987cdef6example2). A request of type instant can have only one subnet ID."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone in which to launch the instances. For example, us-east-2a. Either AvailabilityZone or
    AvailabilityZoneId must be specified in the request, but not both."""

    weighted_capacity: Optional[float] = Field(default=UNSET, alias="WeightedCapacity")
    """The number of units provided by the specified instance type. These are the same units that you chose to set the
    target capacity in terms of instances, or a performance characteristic such as vCPUs, memory, or I/O. If the target
    capacity divided by this value is not a whole number, Amazon EC2 rounds the number of instances to the next whole
    number. If this value is not specified, the default is 1. When specifying weights, the price used in the
    lowest-price and price-capacity-optimized allocation strategies is per unit hour (where the instance price is
    divided by the specified weight). However,"""

    priority: Optional[float] = Field(default=UNSET, alias="Priority")
    """The priority for the launch template override. The highest priority is launched first. If the On-Demand
    AllocationStrategy is set to prioritized, EC2 Fleet uses priority to determine which launch template override to use
    first in fulfilling On-Demand capacity. If the Spot AllocationStrategy is set to capacity-optimized-prioritized, EC2
    Fleet uses priority on a best-effort basis to determine which launch template override to use in fulfilling Spot
    capacity, but optimizes for capacity first. Valid values are whole numbers starting at 0. The lower the number, the
    higher the priority. If no number"""

    placement: Optional[Placement] = Field(default=UNSET, alias="Placement")
    key_name: Optional[str] = Field(default=UNSET, alias="KeyName")
    """The name of the key pair to use for the instances. Supported only for fleets of type instant. For more
    information, see Amazon EC2 key pairs in the Amazon EC2 User Guide."""

    block_device_mappings: Optional[list[FleetBlockDeviceMappingRequest]] = Field(
        default=UNSET, alias="BlockDeviceMappings"
    )
    """The block device mappings, which define the EBS volumes and instance store volumes to attach to the instance at
    launch. Supported only for fleets of type instant. For more information, see Block device mappings for volumes on
    Amazon EC2 instances in the Amazon EC2 User Guide."""

    iam_instance_profile: Optional[FleetIamInstanceProfileSpecificationRequest] = Field(
        default=UNSET, alias="IamInstanceProfile"
    )
    metadata_options: Optional[FleetInstanceMetadataOptionsRequest] = Field(default=UNSET, alias="MetadataOptions")
    instance_requirements: Optional[InstanceRequirementsRequest] = Field(default=UNSET, alias="InstanceRequirements")
    image_id: Optional[str] = Field(default=UNSET, alias="ImageId")
    """The ID of the AMI in the format ami-17characters00000. Alternatively, you can specify a Systems Manager
    parameter, using one of the following formats. The Systems Manager parameter will resolve to an AMI ID on launch. To
    reference a public parameter: resolve:ssm:public-parameter To reference a parameter stored in the same account:
    resolve:ssm:parameter-name resolve:ssm:parameter-name:version-number resolve:ssm:parameter-name:label To reference a
    parameter shared from another Amazon Web Services account: resolve:ssm:parameter-ARN
    resolve:ssm:parameter-ARN:version-number resolve:ssm:parameter-AR"""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The ID of the Availability Zone in which to launch the instances. For example, use2-az1. Either AvailabilityZone
    or AvailabilityZoneId must be specified in the request, but not both."""


class FleetLaunchTemplateOverridesRequestDict(TypedDict):
    instance_type: NotRequired[InstanceTypeAmazonElasticComputeCloudFleetApiOrStr]
    max_price: NotRequired[str]
    subnet_id: NotRequired[str]
    availability_zone: NotRequired[str]
    weighted_capacity: NotRequired[float]
    priority: NotRequired[float]
    placement: NotRequired[PlacementDict]
    key_name: NotRequired[str]
    block_device_mappings: NotRequired[list[FleetBlockDeviceMappingRequestDict]]
    iam_instance_profile: NotRequired[FleetIamInstanceProfileSpecificationRequestDict]
    metadata_options: NotRequired[FleetInstanceMetadataOptionsRequestDict]
    instance_requirements: NotRequired[InstanceRequirementsRequestDict]
    image_id: NotRequired[str]
    availability_zone_id: NotRequired[str]
