from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .block_device_mapping import BlockDeviceMapping, BlockDeviceMappingDict
from .enums.instance_type_variant_oztyro import InstanceTypeVariantOztyroOrStr
from .iam_instance_profile_specification import IamInstanceProfileSpecification, IamInstanceProfileSpecificationDict
from .instance_network_interface_specification import (
    InstanceNetworkInterfaceSpecification,
    InstanceNetworkInterfaceSpecificationDict,
)
from .run_instances_monitoring_enabled import RunInstancesMonitoringEnabled, RunInstancesMonitoringEnabledDict
from .spot_placement import SpotPlacement, SpotPlacementDict


class RequestSpotLaunchSpecification(SdkBaseModel):
    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroupIds")
    """The IDs of the security groups."""

    security_groups: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroups")
    """Not supported."""

    addressing_type: Optional[str] = Field(default=UNSET, alias="AddressingType")
    """Deprecated."""

    block_device_mappings: Optional[list[BlockDeviceMapping]] = Field(default=UNSET, alias="BlockDeviceMappings")
    """The block device mapping entries. You can't specify both a snapshot ID and an encryption value. This is because
    only blank volumes can be encrypted on creation. If a snapshot is the basis for a volume, it is not blank and its
    encryption status is used for the volume encryption status."""

    ebs_optimized: Optional[bool] = Field(default=UNSET, alias="EbsOptimized")
    """Indicates whether the instance is optimized for EBS I/O. This optimization provides dedicated throughput to
    Amazon EBS and an optimized configuration stack to provide optimal EBS I/O performance. This optimization isn't
    available with all instance types. Additional usage charges apply when using an EBS Optimized instance. Default:
    false"""

    iam_instance_profile: Optional[IamInstanceProfileSpecification] = Field(default=UNSET, alias="IamInstanceProfile")
    image_id: Optional[str] = Field(default=UNSET, alias="ImageId")
    """The ID of the AMI."""

    instance_type: Optional[InstanceTypeVariantOztyroOrStr] = Field(default=UNSET, alias="InstanceType")
    """The instance type. Only one instance type can be specified."""

    kernel_id: Optional[str] = Field(default=UNSET, alias="KernelId")
    """The ID of the kernel."""

    key_name: Optional[str] = Field(default=UNSET, alias="KeyName")
    """The name of the key pair."""

    monitoring: Optional[RunInstancesMonitoringEnabled] = Field(default=UNSET, alias="Monitoring")
    network_interfaces: Optional[list[InstanceNetworkInterfaceSpecification]] = Field(
        default=UNSET, alias="NetworkInterfaces"
    )
    """The network interfaces. If you specify a network interface, you must specify subnet IDs and security group IDs
    using the network interface."""

    placement: Optional[SpotPlacement] = Field(default=UNSET, alias="Placement")
    ramdisk_id: Optional[str] = Field(default=UNSET, alias="RamdiskId")
    """The ID of the RAM disk."""

    subnet_id: Optional[str] = Field(default=UNSET, alias="SubnetId")
    """The ID of the subnet in which to launch the instance."""

    user_data: Optional[str] = Field(default=UNSET, alias="UserData")
    """The base64-encoded user data that instances use when starting up. User data is limited to 16 KB."""


class RequestSpotLaunchSpecificationDict(TypedDict):
    security_group_ids: NotRequired[list[str]]
    security_groups: NotRequired[list[str]]
    addressing_type: NotRequired[str]
    block_device_mappings: NotRequired[list[BlockDeviceMappingDict]]
    ebs_optimized: NotRequired[bool]
    iam_instance_profile: NotRequired[IamInstanceProfileSpecificationDict]
    image_id: NotRequired[str]
    instance_type: NotRequired[InstanceTypeVariantOztyroOrStr]
    kernel_id: NotRequired[str]
    key_name: NotRequired[str]
    monitoring: NotRequired[RunInstancesMonitoringEnabledDict]
    network_interfaces: NotRequired[list[InstanceNetworkInterfaceSpecificationDict]]
    placement: NotRequired[SpotPlacementDict]
    ramdisk_id: NotRequired[str]
    subnet_id: NotRequired[str]
    user_data: NotRequired[str]
