from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .block_device_mapping import BlockDeviceMapping, BlockDeviceMappingDict
from .enums.instance_type_variant_zyktke import InstanceTypeVariantZyktkeOrStr
from .group_identifier import GroupIdentifier, GroupIdentifierDict
from .iam_instance_profile_specification import IamInstanceProfileSpecification, IamInstanceProfileSpecificationDict
from .instance_network_interface_specification import (
    InstanceNetworkInterfaceSpecification,
    InstanceNetworkInterfaceSpecificationDict,
)
from .instance_requirements import InstanceRequirements, InstanceRequirementsDict
from .spot_fleet_monitoring import SpotFleetMonitoring, SpotFleetMonitoringDict
from .spot_fleet_tag_specification import SpotFleetTagSpecification, SpotFleetTagSpecificationDict
from .spot_placement import SpotPlacement, SpotPlacementDict


class SpotFleetLaunchSpecification(SdkBaseModel):
    addressing_type: Optional[str] = Field(default=UNSET, alias="AddressingType")
    """Deprecated."""

    block_device_mappings: Optional[list[BlockDeviceMapping]] = Field(default=UNSET, alias="BlockDeviceMappings")
    """One or more block devices that are mapped to the Spot Instances. You can't specify both a snapshot ID and an
    encryption value. This is because only blank volumes can be encrypted on creation. If a snapshot is the basis for a
    volume, it is not blank and its encryption status is used for the volume encryption status."""

    ebs_optimized: Optional[bool] = Field(default=UNSET, alias="EbsOptimized")
    """Indicates whether the instances are optimized for EBS I/O. This optimization provides dedicated throughput to
    Amazon EBS and an optimized configuration stack to provide optimal EBS I/O performance. This optimization isn't
    available with all instance types. Additional usage charges apply when using an EBS Optimized instance. Default:
    false"""

    iam_instance_profile: Optional[IamInstanceProfileSpecification] = Field(default=UNSET, alias="IamInstanceProfile")
    image_id: Optional[str] = Field(default=UNSET, alias="ImageId")
    """The ID of the AMI."""

    instance_type: Optional[InstanceTypeVariantZyktkeOrStr] = Field(default=UNSET, alias="InstanceType")
    """The instance type."""

    kernel_id: Optional[str] = Field(default=UNSET, alias="KernelId")
    """The ID of the kernel."""

    key_name: Optional[str] = Field(default=UNSET, alias="KeyName")
    """The name of the key pair."""

    monitoring: Optional[SpotFleetMonitoring] = Field(default=UNSET, alias="Monitoring")
    network_interfaces: Optional[list[InstanceNetworkInterfaceSpecification]] = Field(
        default=UNSET, alias="NetworkInterfaces"
    )
    """The network interfaces. SpotFleetLaunchSpecification does not support Elastic Fabric Adapter (EFA). You must use
    LaunchTemplateConfig instead."""

    placement: Optional[SpotPlacement] = Field(default=UNSET, alias="Placement")
    ramdisk_id: Optional[str] = Field(default=UNSET, alias="RamdiskId")
    """The ID of the RAM disk. Some kernels require additional drivers at launch. Check the kernel requirements for
    information about whether you need to specify a RAM disk. To find kernel requirements, refer to the Amazon Web
    Services Resource Center and search for the kernel ID."""

    spot_price: Optional[str] = Field(default=UNSET, alias="SpotPrice")
    """The maximum price per unit hour that you are willing to pay for a Spot Instance. We do not recommend using this
    parameter because it can lead to increased interruptions. If you do not specify this parameter, you will pay the
    current Spot price. If you specify a maximum price, your instances will be interrupted more frequently than if you
    do not specify this parameter."""

    subnet_id: Optional[str] = Field(default=UNSET, alias="SubnetId")
    """The IDs of the subnets in which to launch the instances. To specify multiple subnets, separate them using commas;
    for example, "subnet-1234abcdeexample1, subnet-0987cdef6example2". If you specify a network interface, you must
    specify any subnets as part of the network interface instead of using this parameter."""

    user_data: Optional[str] = Field(default=UNSET, alias="UserData")
    """The base64-encoded user data that instances use when starting up. User data is limited to 16 KB."""

    weighted_capacity: Optional[float] = Field(default=UNSET, alias="WeightedCapacity")
    """The number of units provided by the specified instance type. These are the same units that you chose to set the
    target capacity in terms of instances, or a performance characteristic such as vCPUs, memory, or I/O. If the target
    capacity divided by this value is not a whole number, Amazon EC2 rounds the number of instances to the next whole
    number. If this value is not specified, the default is 1. When specifying weights, the price used in the lowestPrice
    and priceCapacityOptimized allocation strategies is per unit hour (where the instance price is divided by the
    specified weight). However, if"""

    tag_specifications: Optional[list[SpotFleetTagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply during creation."""

    instance_requirements: Optional[InstanceRequirements] = Field(default=UNSET, alias="InstanceRequirements")
    security_groups: Optional[list[GroupIdentifier]] = Field(default=UNSET, alias="SecurityGroups")
    """The security groups. If you specify a network interface, you must specify any security groups as part of the
    network interface instead of using this parameter."""


class SpotFleetLaunchSpecificationDict(TypedDict):
    addressing_type: NotRequired[str]
    block_device_mappings: NotRequired[list[BlockDeviceMappingDict]]
    ebs_optimized: NotRequired[bool]
    iam_instance_profile: NotRequired[IamInstanceProfileSpecificationDict]
    image_id: NotRequired[str]
    instance_type: NotRequired[InstanceTypeVariantZyktkeOrStr]
    kernel_id: NotRequired[str]
    key_name: NotRequired[str]
    monitoring: NotRequired[SpotFleetMonitoringDict]
    network_interfaces: NotRequired[list[InstanceNetworkInterfaceSpecificationDict]]
    placement: NotRequired[SpotPlacementDict]
    ramdisk_id: NotRequired[str]
    spot_price: NotRequired[str]
    subnet_id: NotRequired[str]
    user_data: NotRequired[str]
    weighted_capacity: NotRequired[float]
    tag_specifications: NotRequired[list[SpotFleetTagSpecificationDict]]
    instance_requirements: NotRequired[InstanceRequirementsDict]
    security_groups: NotRequired[list[GroupIdentifierDict]]
