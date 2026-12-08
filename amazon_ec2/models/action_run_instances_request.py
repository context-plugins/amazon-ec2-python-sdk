from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .block_device_mapping import BlockDeviceMapping, BlockDeviceMappingDict
from .capacity_reservation_specification import CapacityReservationSpecification, CapacityReservationSpecificationDict
from .cpu_options_request import CpuOptionsRequest, CpuOptionsRequestDict
from .credit_specification_request import CreditSpecificationRequest, CreditSpecificationRequestDict
from .elastic_gpu_specification import ElasticGpuSpecification, ElasticGpuSpecificationDict
from .elastic_inference_accelerator import ElasticInferenceAccelerator, ElasticInferenceAcceleratorDict
from .enclave_options_request import EnclaveOptionsRequest, EnclaveOptionsRequestDict
from .enums.instance_initiated_shutdown_behavior_variant_tfjxcl import (
    InstanceInitiatedShutdownBehaviorVariantTfjxclOrStr,
)
from .enums.instance_type_variant_xzsykr import InstanceTypeVariantXzsykrOrStr
from .hibernation_options_request import HibernationOptionsRequest, HibernationOptionsRequestDict
from .iam_instance_profile_specification import IamInstanceProfileSpecification, IamInstanceProfileSpecificationDict
from .instance_ipv6_address import InstanceIpv6Address, InstanceIpv6AddressDict
from .instance_maintenance_options_request import (
    InstanceMaintenanceOptionsRequest,
    InstanceMaintenanceOptionsRequestDict,
)
from .instance_market_options_request import InstanceMarketOptionsRequest, InstanceMarketOptionsRequestDict
from .instance_metadata_options_request import InstanceMetadataOptionsRequest, InstanceMetadataOptionsRequestDict
from .instance_network_interface_specification import (
    InstanceNetworkInterfaceSpecification,
    InstanceNetworkInterfaceSpecificationDict,
)
from .instance_network_performance_options_request import (
    InstanceNetworkPerformanceOptionsRequest,
    InstanceNetworkPerformanceOptionsRequestDict,
)
from .instance_secondary_interface_specification_request import (
    InstanceSecondaryInterfaceSpecificationRequest,
    InstanceSecondaryInterfaceSpecificationRequestDict,
)
from .launch_template_specification import LaunchTemplateSpecification, LaunchTemplateSpecificationDict
from .license_configuration_request import LicenseConfigurationRequest, LicenseConfigurationRequestDict
from .operator_request import OperatorRequest, OperatorRequestDict
from .placement import Placement, PlacementDict
from .private_dns_name_options_request import PrivateDnsNameOptionsRequest, PrivateDnsNameOptionsRequestDict
from .run_instances_monitoring_enabled import RunInstancesMonitoringEnabled, RunInstancesMonitoringEnabledDict
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionRunInstancesRequest(SdkBaseModel):
    action: Literal["RunInstances"] = Field(default="RunInstances", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    block_device_mappings: Optional[list[BlockDeviceMapping]] = Field(default=UNSET, alias="BlockDeviceMappings")
    """The block device mapping, which defines the EBS volumes and instance store volumes to attach to the instance at
    launch. For more information, see Block device mappings in the Amazon EC2 User Guide."""

    image_id: Optional[str] = Field(default=UNSET, alias="ImageId")
    """The ID of the AMI. An AMI ID is required to launch an instance and must be specified here or in a launch
    template."""

    instance_type: Optional[InstanceTypeVariantXzsykrOrStr] = Field(default=UNSET, alias="InstanceType")
    """The instance type. For more information, see Amazon EC2 Instance Types Guide."""

    ipv6_address_count: Optional[int] = Field(default=UNSET, alias="Ipv6AddressCount")
    """The number of IPv6 addresses to associate with the primary network interface. Amazon EC2 chooses the IPv6
    addresses from the range of your subnet. You cannot specify this option and the option to assign specific IPv6
    addresses in the same request. You can specify this option if you've specified a minimum number of instances to
    launch. You cannot specify this option and the network interfaces option in the same request."""

    ipv6_addresses: Optional[list[InstanceIpv6Address]] = Field(default=UNSET, alias="Ipv6Addresses")
    """The IPv6 addresses from the range of the subnet to associate with the primary network interface. You cannot
    specify this option and the option to assign a number of IPv6 addresses in the same request. You cannot specify this
    option if you've specified a minimum number of instances to launch. You cannot specify this option and the network
    interfaces option in the same request."""

    kernel_id: Optional[str] = Field(default=UNSET, alias="KernelId")
    """The ID of the kernel. We recommend that you use PV-GRUB instead of kernels and RAM disks. For more information,
    see PV-GRUB in the Amazon EC2 User Guide."""

    key_name: Optional[str] = Field(default=UNSET, alias="KeyName")
    """The name of the key pair. For more information, see Create a key pair for your EC2 instance. If you do not
    specify a key pair, you can't connect to the instance unless you choose an AMI that is configured to allow users
    another way to log in."""

    max_count: int = Field(alias="MaxCount")
    """The maximum number of instances to launch. If you specify a value that is more capacity than Amazon EC2 can
    launch in the target Availability Zone, Amazon EC2 launches the largest possible number of instances above the
    specified minimum count. Constraints: Between 1 and the quota for the specified instance type for your account for
    this Region. For more information, see Amazon EC2 instance type quotas."""

    min_count: int = Field(alias="MinCount")
    """The minimum number of instances to launch. If you specify a value that is more capacity than Amazon EC2 can
    provide in the target Availability Zone, Amazon EC2 does not launch any instances. Constraints: Between 1 and the
    quota for the specified instance type for your account for this Region. For more information, see Amazon EC2
    instance type quotas."""

    monitoring: Optional[RunInstancesMonitoringEnabled] = Field(default=UNSET, alias="Monitoring")
    placement: Optional[Placement] = Field(default=UNSET, alias="Placement")
    ramdisk_id: Optional[str] = Field(default=UNSET, alias="RamdiskId")
    """The ID of the RAM disk to select. Some kernels require additional drivers at launch. Check the kernel
    requirements for information about whether you need to specify a RAM disk. To find kernel requirements, go to the
    Amazon Web Services Resource Center and search for the kernel ID. We recommend that you use PV-GRUB instead of
    kernels and RAM disks. For more information, see PV-GRUB in the Amazon EC2 User Guide."""

    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroupIds")
    """The IDs of the security groups. If you specify a network interface, you must specify any security groups as part
    of the network interface instead of using this parameter."""

    security_groups: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroups")
    """[Default VPC] The names of the security groups. If you specify a network interface, you must specify any security
    groups as part of the network interface instead of using this parameter. Default: Amazon EC2 uses the default
    security group."""

    subnet_id: Optional[str] = Field(default=UNSET, alias="SubnetId")
    """The ID of the subnet to launch the instance into. If you specify a network interface, you must specify any
    subnets as part of the network interface instead of using this parameter."""

    user_data: Optional[str] = Field(default=UNSET, alias="UserData")
    """The user data to make available to the instance. User data must be base64-encoded. Depending on the tool or SDK
    that you're using, the base64-encoding might be performed for you. For more information, see Run commands at launch
    using instance user data."""

    elastic_gpu_specification: Optional[list[ElasticGpuSpecification]] = Field(
        default=UNSET, alias="ElasticGpuSpecification"
    )
    """An elastic GPU to associate with the instance. Amazon Elastic Graphics reached end of life on January 8, 2024."""

    elastic_inference_accelerators: Optional[list[ElasticInferenceAccelerator]] = Field(
        default=UNSET, alias="ElasticInferenceAccelerators"
    )
    """An elastic inference accelerator to associate with the instance. Amazon Elastic Inference is no longer
    available."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply to the resources that are created during instance launch. You can specify tags for the
    following resources only: Instances Volumes Spot Instance requests Network interfaces To tag a resource after it has
    been created, see CreateTags."""

    launch_template: Optional[LaunchTemplateSpecification] = Field(default=UNSET, alias="LaunchTemplate")
    instance_market_options: Optional[InstanceMarketOptionsRequest] = Field(
        default=UNSET, alias="InstanceMarketOptions"
    )
    credit_specification: Optional[CreditSpecificationRequest] = Field(default=UNSET, alias="CreditSpecification")
    cpu_options: Optional[CpuOptionsRequest] = Field(default=UNSET, alias="CpuOptions")
    capacity_reservation_specification: Optional[CapacityReservationSpecification] = Field(
        default=UNSET, alias="CapacityReservationSpecification"
    )
    hibernation_options: Optional[HibernationOptionsRequest] = Field(default=UNSET, alias="HibernationOptions")
    license_specifications: Optional[list[LicenseConfigurationRequest]] = Field(
        default=UNSET, alias="LicenseSpecifications"
    )
    """The license configurations."""

    metadata_options: Optional[InstanceMetadataOptionsRequest] = Field(default=UNSET, alias="MetadataOptions")
    enclave_options: Optional[EnclaveOptionsRequest] = Field(default=UNSET, alias="EnclaveOptions")
    private_dns_name_options: Optional[PrivateDnsNameOptionsRequest] = Field(
        default=UNSET, alias="PrivateDnsNameOptions"
    )
    maintenance_options: Optional[InstanceMaintenanceOptionsRequest] = Field(default=UNSET, alias="MaintenanceOptions")
    disable_api_stop: Optional[bool] = Field(default=UNSET, alias="DisableApiStop")
    """Indicates whether an instance is enabled for stop protection. For more information, see Enable stop protection
    for your EC2 instances."""

    enable_primary_ipv6: Optional[bool] = Field(default=UNSET, alias="EnablePrimaryIpv6")
    """If you’re launching an instance into a dual-stack or IPv6-only subnet, you can enable assigning a primary IPv6
    address. A primary IPv6 address is an IPv6 GUA address associated with an ENI that you have enabled to use a primary
    IPv6 address. Use this option if an instance relies on its IPv6 address not changing. When you launch the instance,
    Amazon Web Services will automatically assign an IPv6 address associated with the ENI attached to your instance to
    be the primary IPv6 address. Once you enable an IPv6 GUA address to be a primary IPv6, you cannot disable it. When
    you enable an IPv6 GUA add"""

    network_performance_options: Optional[InstanceNetworkPerformanceOptionsRequest] = Field(
        default=UNSET, alias="NetworkPerformanceOptions"
    )
    operator: Optional[OperatorRequest] = Field(default=UNSET, alias="Operator")
    secondary_interfaces: Optional[list[InstanceSecondaryInterfaceSpecificationRequest]] = Field(
        default=UNSET, alias="SecondaryInterfaces"
    )
    """The secondary interfaces to associate with the instance."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the operation, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    disable_api_termination: Optional[bool] = Field(default=UNSET, alias="DisableApiTermination")
    """Indicates whether termination protection is enabled for the instance. The default is false, which means that you
    can terminate the instance using the Amazon EC2 console, command line tools, or API. You can enable termination
    protection when you launch an instance, while the instance is running, or while the instance is stopped."""

    instance_initiated_shutdown_behavior: Optional[InstanceInitiatedShutdownBehaviorVariantTfjxclOrStr] = Field(
        default=UNSET, alias="InstanceInitiatedShutdownBehavior"
    )
    """Indicates whether an instance stops or terminates when you initiate shutdown from the instance (using the
    operating system command for system shutdown). Default: stop"""

    private_ip_address: Optional[str] = Field(default=UNSET, alias="PrivateIpAddress")
    """The primary IPv4 address. You must specify a value from the IPv4 address range of the subnet. Only one private IP
    address can be designated as primary. You can't specify this option if you've specified the option to designate a
    private IP address as the primary IP address in a network interface specification. You cannot specify this option if
    you're launching more than one instance in the request. You cannot specify this option and the network interfaces
    option in the same request."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier you provide to ensure the idempotency of the request. If you do not specify a
    client token, a randomly generated token is used for the request to ensure idempotency. For more information, see
    Ensuring idempotency in Amazon EC2 API requests. Constraints: Maximum 64 ASCII characters"""

    additional_info: Optional[str] = Field(default=UNSET, alias="AdditionalInfo")
    """Reserved."""

    network_interfaces: Optional[list[InstanceNetworkInterfaceSpecification]] = Field(
        default=UNSET, alias="NetworkInterfaces"
    )
    """The network interfaces to associate with the instance."""

    iam_instance_profile: Optional[IamInstanceProfileSpecification] = Field(default=UNSET, alias="IamInstanceProfile")
    ebs_optimized: Optional[bool] = Field(default=UNSET, alias="EbsOptimized")
    """Indicates whether the instance is optimized for Amazon EBS I/O. This optimization provides dedicated throughput
    to Amazon EBS and an optimized configuration stack to provide optimal Amazon EBS I/O performance. This optimization
    isn't available with all instance types. Additional usage charges apply when using an EBS-optimized instance.
    Default: false"""


class ActionRunInstancesRequestDict(TypedDict):
    action: Literal["RunInstances"]
    version: Literal["2016-11-15"]
    block_device_mappings: NotRequired[list[BlockDeviceMappingDict]]
    image_id: NotRequired[str]
    instance_type: NotRequired[InstanceTypeVariantXzsykrOrStr]
    ipv6_address_count: NotRequired[int]
    ipv6_addresses: NotRequired[list[InstanceIpv6AddressDict]]
    kernel_id: NotRequired[str]
    key_name: NotRequired[str]
    max_count: int
    min_count: int
    monitoring: NotRequired[RunInstancesMonitoringEnabledDict]
    placement: NotRequired[PlacementDict]
    ramdisk_id: NotRequired[str]
    security_group_ids: NotRequired[list[str]]
    security_groups: NotRequired[list[str]]
    subnet_id: NotRequired[str]
    user_data: NotRequired[str]
    elastic_gpu_specification: NotRequired[list[ElasticGpuSpecificationDict]]
    elastic_inference_accelerators: NotRequired[list[ElasticInferenceAcceleratorDict]]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    launch_template: NotRequired[LaunchTemplateSpecificationDict]
    instance_market_options: NotRequired[InstanceMarketOptionsRequestDict]
    credit_specification: NotRequired[CreditSpecificationRequestDict]
    cpu_options: NotRequired[CpuOptionsRequestDict]
    capacity_reservation_specification: NotRequired[CapacityReservationSpecificationDict]
    hibernation_options: NotRequired[HibernationOptionsRequestDict]
    license_specifications: NotRequired[list[LicenseConfigurationRequestDict]]
    metadata_options: NotRequired[InstanceMetadataOptionsRequestDict]
    enclave_options: NotRequired[EnclaveOptionsRequestDict]
    private_dns_name_options: NotRequired[PrivateDnsNameOptionsRequestDict]
    maintenance_options: NotRequired[InstanceMaintenanceOptionsRequestDict]
    disable_api_stop: NotRequired[bool]
    enable_primary_ipv6: NotRequired[bool]
    network_performance_options: NotRequired[InstanceNetworkPerformanceOptionsRequestDict]
    operator: NotRequired[OperatorRequestDict]
    secondary_interfaces: NotRequired[list[InstanceSecondaryInterfaceSpecificationRequestDict]]
    dry_run: NotRequired[bool]
    disable_api_termination: NotRequired[bool]
    instance_initiated_shutdown_behavior: NotRequired[InstanceInitiatedShutdownBehaviorVariantTfjxclOrStr]
    private_ip_address: NotRequired[str]
    client_token: NotRequired[str]
    additional_info: NotRequired[str]
    network_interfaces: NotRequired[list[InstanceNetworkInterfaceSpecificationDict]]
    iam_instance_profile: NotRequired[IamInstanceProfileSpecificationDict]
    ebs_optimized: NotRequired[bool]
