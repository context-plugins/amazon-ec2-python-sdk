from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .scheduled_instances_block_device_mapping import (
    ScheduledInstancesBlockDeviceMapping,
    ScheduledInstancesBlockDeviceMappingDict,
)
from .scheduled_instances_iam_instance_profile import (
    ScheduledInstancesIamInstanceProfile,
    ScheduledInstancesIamInstanceProfileDict,
)
from .scheduled_instances_monitoring import ScheduledInstancesMonitoring, ScheduledInstancesMonitoringDict
from .scheduled_instances_network_interface import (
    ScheduledInstancesNetworkInterface,
    ScheduledInstancesNetworkInterfaceDict,
)
from .scheduled_instances_placement import ScheduledInstancesPlacement, ScheduledInstancesPlacementDict


class ScheduledInstancesLaunchSpecification(SdkBaseModel):
    block_device_mappings: Optional[list[ScheduledInstancesBlockDeviceMapping]] = Field(
        default=UNSET, alias="BlockDeviceMappings"
    )
    """The block device mapping entries."""

    ebs_optimized: Optional[bool] = Field(default=UNSET, alias="EbsOptimized")
    """Indicates whether the instances are optimized for EBS I/O. This optimization provides dedicated throughput to
    Amazon EBS and an optimized configuration stack to provide optimal EBS I/O performance. This optimization isn't
    available with all instance types. Additional usage charges apply when using an EBS-optimized instance. Default:
    false"""

    iam_instance_profile: Optional[ScheduledInstancesIamInstanceProfile] = Field(
        default=UNSET, alias="IamInstanceProfile"
    )
    image_id: str = Field(alias="ImageId")
    """The ID of the Amazon Machine Image (AMI)."""

    instance_type: Optional[str] = Field(default=UNSET, alias="InstanceType")
    """The instance type."""

    kernel_id: Optional[str] = Field(default=UNSET, alias="KernelId")
    """The ID of the kernel."""

    key_name: Optional[str] = Field(default=UNSET, alias="KeyName")
    """The name of the key pair."""

    monitoring: Optional[ScheduledInstancesMonitoring] = Field(default=UNSET, alias="Monitoring")
    network_interfaces: Optional[list[ScheduledInstancesNetworkInterface]] = Field(
        default=UNSET, alias="NetworkInterfaces"
    )
    """The network interfaces."""

    placement: Optional[ScheduledInstancesPlacement] = Field(default=UNSET, alias="Placement")
    ramdisk_id: Optional[str] = Field(default=UNSET, alias="RamdiskId")
    """The ID of the RAM disk."""

    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroupIds")
    """The IDs of the security groups."""

    subnet_id: Optional[str] = Field(default=UNSET, alias="SubnetId")
    """The ID of the subnet in which to launch the instances."""

    user_data: Optional[str] = Field(default=UNSET, alias="UserData")
    """The base64-encoded MIME user data."""


class ScheduledInstancesLaunchSpecificationDict(TypedDict):
    block_device_mappings: NotRequired[list[ScheduledInstancesBlockDeviceMappingDict]]
    ebs_optimized: NotRequired[bool]
    iam_instance_profile: NotRequired[ScheduledInstancesIamInstanceProfileDict]
    image_id: str
    instance_type: NotRequired[str]
    kernel_id: NotRequired[str]
    key_name: NotRequired[str]
    monitoring: NotRequired[ScheduledInstancesMonitoringDict]
    network_interfaces: NotRequired[list[ScheduledInstancesNetworkInterfaceDict]]
    placement: NotRequired[ScheduledInstancesPlacementDict]
    ramdisk_id: NotRequired[str]
    security_group_ids: NotRequired[list[str]]
    subnet_id: NotRequired[str]
    user_data: NotRequired[str]
