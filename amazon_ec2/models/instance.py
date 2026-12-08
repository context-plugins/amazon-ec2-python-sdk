from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .capacity_reservation_specification_response import (
    CapacityReservationSpecificationResponse,
    CapacityReservationSpecificationResponseDict,
)
from .cpu_options import CpuOptions, CpuOptionsDict
from .elastic_gpu_association import ElasticGpuAssociation, ElasticGpuAssociationDict
from .elastic_inference_accelerator_association import (
    ElasticInferenceAcceleratorAssociation,
    ElasticInferenceAcceleratorAssociationDict,
)
from .enclave_options import EnclaveOptions, EnclaveOptionsDict
from .enums.architecture import ArchitectureOrStr
from .enums.boot_mode_amazon_elastic_compute_cloud_instances_api import (
    BootModeAmazonElasticComputeCloudInstancesApiOrStr,
)
from .enums.current_instance_boot_mode import CurrentInstanceBootModeOrStr
from .enums.hypervisor_amazon_elastic_compute_cloud_instances_api import (
    HypervisorAmazonElasticComputeCloudInstancesApiOrStr,
)
from .enums.instance_lifecycle import InstanceLifecycleOrStr
from .enums.instance_type_variant_zyktke import InstanceTypeVariantZyktkeOrStr
from .enums.platform_instance import PlatformInstanceOrStr
from .enums.root_device_type_amazon_elastic_compute_cloud_instances_api import (
    RootDeviceTypeAmazonElasticComputeCloudInstancesApiOrStr,
)
from .enums.virtualization_type_amazon_elastic_compute_cloud_instances_api import (
    VirtualizationTypeAmazonElasticComputeCloudInstancesApiOrStr,
)
from .group_identifier import GroupIdentifier, GroupIdentifierDict
from .hibernation_options import HibernationOptions, HibernationOptionsDict
from .iam_instance_profile import IamInstanceProfile, IamInstanceProfileDict
from .instance_block_device_mapping import InstanceBlockDeviceMapping, InstanceBlockDeviceMappingDict
from .instance_maintenance_options import InstanceMaintenanceOptions, InstanceMaintenanceOptionsDict
from .instance_metadata_options_response import InstanceMetadataOptionsResponse, InstanceMetadataOptionsResponseDict
from .instance_network_interface import InstanceNetworkInterface, InstanceNetworkInterfaceDict
from .instance_network_performance_options import (
    InstanceNetworkPerformanceOptions,
    InstanceNetworkPerformanceOptionsDict,
)
from .instance_secondary_interface import InstanceSecondaryInterface, InstanceSecondaryInterfaceDict
from .instance_state import InstanceState, InstanceStateDict
from .license_configuration import LicenseConfiguration, LicenseConfigurationDict
from .monitoring import Monitoring, MonitoringDict
from .operator_response import OperatorResponse, OperatorResponseDict
from .placement import Placement, PlacementDict
from .private_dns_name_options_response import PrivateDnsNameOptionsResponse, PrivateDnsNameOptionsResponseDict
from .product_code import ProductCode, ProductCodeDict
from .state_reason import StateReason, StateReasonDict
from .tag_model import TagModel, TagModelDict


class Instance(SdkBaseModel):
    architecture: Optional[ArchitectureOrStr] = Field(default=UNSET, alias="Architecture")
    """The architecture of the image."""

    block_device_mappings: Optional[list[InstanceBlockDeviceMapping]] = Field(
        default=UNSET, alias="BlockDeviceMappings"
    )
    """Any block device mapping entries for the instance."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """The idempotency token you provided when you launched the instance, if applicable."""

    ebs_optimized: Optional[bool] = Field(default=UNSET, alias="EbsOptimized")
    """Indicates whether the instance is optimized for Amazon EBS I/O. This optimization provides dedicated throughput
    to Amazon EBS and an optimized configuration stack to provide optimal I/O performance. This optimization isn't
    available with all instance types. Additional usage charges apply when using an EBS Optimized instance."""

    ena_support: Optional[bool] = Field(default=UNSET, alias="EnaSupport")
    """Specifies whether enhanced networking with ENA is enabled."""

    hypervisor: Optional[HypervisorAmazonElasticComputeCloudInstancesApiOrStr] = Field(
        default=UNSET, alias="Hypervisor"
    )
    """The hypervisor type of the instance. The value xen is used for both Xen and Nitro hypervisors."""

    iam_instance_profile: Optional[IamInstanceProfile] = Field(default=UNSET, alias="IamInstanceProfile")
    instance_lifecycle: Optional[InstanceLifecycleOrStr] = Field(default=UNSET, alias="InstanceLifecycle")
    """Indicates whether this is a Spot Instance or a Scheduled Instance."""

    elastic_gpu_associations: Optional[list[ElasticGpuAssociation]] = Field(
        default=UNSET, alias="ElasticGpuAssociations"
    )
    """Deprecated. Amazon Elastic Graphics reached end of life on January 8, 2024."""

    elastic_inference_accelerator_associations: Optional[list[ElasticInferenceAcceleratorAssociation]] = Field(
        default=UNSET, alias="ElasticInferenceAcceleratorAssociations"
    )
    """Deprecated Amazon Elastic Inference is no longer available."""

    network_interfaces: Optional[list[InstanceNetworkInterface]] = Field(default=UNSET, alias="NetworkInterfaces")
    """The network interfaces for the instance."""

    outpost_arn: Optional[str] = Field(default=UNSET, alias="OutpostArn")
    """The Amazon Resource Name (ARN) of the Outpost."""

    root_device_name: Optional[str] = Field(default=UNSET, alias="RootDeviceName")
    """The device name of the root device volume (for example, /dev/sda1)."""

    root_device_type: Optional[RootDeviceTypeAmazonElasticComputeCloudInstancesApiOrStr] = Field(
        default=UNSET, alias="RootDeviceType"
    )
    """The root device type used by the AMI. The AMI can use an EBS volume or an instance store volume."""

    security_groups: Optional[list[GroupIdentifier]] = Field(default=UNSET, alias="SecurityGroups")
    """The security groups for the instance."""

    source_dest_check: Optional[bool] = Field(default=UNSET, alias="SourceDestCheck")
    """Indicates whether source/destination checking is enabled."""

    spot_instance_request_id: Optional[str] = Field(default=UNSET, alias="SpotInstanceRequestId")
    """If the request is a Spot Instance request, the ID of the request."""

    sriov_net_support: Optional[str] = Field(default=UNSET, alias="SriovNetSupport")
    """Specifies whether enhanced networking with the Intel 82599 Virtual Function interface is enabled."""

    state_reason: Optional[StateReason] = Field(default=UNSET, alias="StateReason")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Any tags assigned to the instance."""

    virtualization_type: Optional[VirtualizationTypeAmazonElasticComputeCloudInstancesApiOrStr] = Field(
        default=UNSET, alias="VirtualizationType"
    )
    """The virtualization type of the instance."""

    cpu_options: Optional[CpuOptions] = Field(default=UNSET, alias="CpuOptions")
    capacity_block_id: Optional[str] = Field(default=UNSET, alias="CapacityBlockId")
    """The ID of the Capacity Block. For P5 instances, a Capacity Block ID refers to a group of instances. For Trn2u
    instances, a capacity block ID refers to an EC2 UltraServer."""

    capacity_reservation_id: Optional[str] = Field(default=UNSET, alias="CapacityReservationId")
    """The ID of the Capacity Reservation."""

    capacity_reservation_specification: Optional[CapacityReservationSpecificationResponse] = Field(
        default=UNSET, alias="CapacityReservationSpecification"
    )
    hibernation_options: Optional[HibernationOptions] = Field(default=UNSET, alias="HibernationOptions")
    licenses: Optional[list[LicenseConfiguration]] = Field(default=UNSET, alias="Licenses")
    """The license configurations for the instance."""

    metadata_options: Optional[InstanceMetadataOptionsResponse] = Field(default=UNSET, alias="MetadataOptions")
    enclave_options: Optional[EnclaveOptions] = Field(default=UNSET, alias="EnclaveOptions")
    boot_mode: Optional[BootModeAmazonElasticComputeCloudInstancesApiOrStr] = Field(default=UNSET, alias="BootMode")
    """The boot mode that was specified by the AMI. If the value is uefi-preferred, the AMI supports both UEFI and
    Legacy BIOS. The currentInstanceBootMode parameter is the boot mode that is used to boot the instance at launch or
    start. The operating system contained in the AMI must be configured to support the specified boot mode. For more
    information, see Boot modes in the Amazon EC2 User Guide."""

    platform_details: Optional[str] = Field(default=UNSET, alias="PlatformDetails")
    """The platform details value for the instance. For more information, see AMI billing information fields in the
    Amazon EC2 User Guide."""

    usage_operation: Optional[str] = Field(default=UNSET, alias="UsageOperation")
    """The usage operation value for the instance. For more information, see AMI billing information fields in the
    Amazon EC2 User Guide."""

    usage_operation_update_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UsageOperationUpdateTime")
    """The time that the usage operation was last updated."""

    private_dns_name_options: Optional[PrivateDnsNameOptionsResponse] = Field(
        default=UNSET, alias="PrivateDnsNameOptions"
    )
    ipv6_address: Optional[str] = Field(default=UNSET, alias="Ipv6Address")
    """The IPv6 address assigned to the instance."""

    tpm_support: Optional[str] = Field(default=UNSET, alias="TpmSupport")
    """If the instance is configured for NitroTPM support, the value is v2.0. For more information, see NitroTPM in the
    Amazon EC2 User Guide."""

    maintenance_options: Optional[InstanceMaintenanceOptions] = Field(default=UNSET, alias="MaintenanceOptions")
    current_instance_boot_mode: Optional[CurrentInstanceBootModeOrStr] = Field(
        default=UNSET, alias="CurrentInstanceBootMode"
    )
    """The boot mode that is used to boot the instance at launch or start. For more information, see Boot modes in the
    Amazon EC2 User Guide."""

    network_performance_options: Optional[InstanceNetworkPerformanceOptions] = Field(
        default=UNSET, alias="NetworkPerformanceOptions"
    )
    operator: Optional[OperatorResponse] = Field(default=UNSET, alias="Operator")
    secondary_interfaces: Optional[list[InstanceSecondaryInterface]] = Field(default=UNSET, alias="SecondaryInterfaces")
    """The secondary interfaces for the instance."""

    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of the instance."""

    image_id: Optional[str] = Field(default=UNSET, alias="ImageId")
    """The ID of the AMI used to launch the instance."""

    state: Optional[InstanceState] = Field(default=UNSET, alias="State")
    private_dns_name: Optional[str] = Field(default=UNSET, alias="PrivateDnsName")
    """[IPv4 only] The private DNS hostname name assigned to the instance. This DNS hostname can only be used inside the
    Amazon EC2 network. This name is not available until the instance enters the running state. The Amazon-provided DNS
    server resolves Amazon-provided private DNS hostnames if you've enabled DNS resolution and DNS hostnames in your
    VPC. If you are not using the Amazon-provided DNS server in your VPC, your custom domain name servers must resolve
    the hostname as appropriate."""

    public_dns_name: Optional[str] = Field(default=UNSET, alias="PublicDnsName")
    """The public DNS name assigned to the instance. This name is not available until the instance enters the running
    state. This name is only available if you've enabled DNS hostnames for your VPC. The format of this name depends on
    the public hostname type."""

    state_transition_reason: Optional[str] = Field(default=UNSET, alias="StateTransitionReason")
    """The reason for the most recent state transition. This might be an empty string."""

    key_name: Optional[str] = Field(default=UNSET, alias="KeyName")
    """The name of the key pair, if this instance was launched with an associated key pair."""

    ami_launch_index: Optional[int] = Field(default=UNSET, alias="AmiLaunchIndex")
    """The AMI launch index, which can be used to find this instance in the launch group."""

    product_codes: Optional[list[ProductCode]] = Field(default=UNSET, alias="ProductCodes")
    """The product codes attached to this instance, if applicable."""

    instance_type: Optional[InstanceTypeVariantZyktkeOrStr] = Field(default=UNSET, alias="InstanceType")
    """The instance type."""

    launch_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LaunchTime")
    """The time that the instance was last launched. To determine the time that instance was first launched, see the
    attachment time for the primary network interface."""

    placement: Optional[Placement] = Field(default=UNSET, alias="Placement")
    kernel_id: Optional[str] = Field(default=UNSET, alias="KernelId")
    """The kernel associated with this instance, if applicable."""

    ramdisk_id: Optional[str] = Field(default=UNSET, alias="RamdiskId")
    """The RAM disk associated with this instance, if applicable."""

    platform: Optional[PlatformInstanceOrStr] = Field(default=UNSET, alias="Platform")
    """The platform. This value is windows for Windows instances; otherwise, it is empty."""

    monitoring: Optional[Monitoring] = Field(default=UNSET, alias="Monitoring")
    subnet_id: Optional[str] = Field(default=UNSET, alias="SubnetId")
    """The ID of the subnet in which the instance is running."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The ID of the VPC in which the instance is running."""

    private_ip_address: Optional[str] = Field(default=UNSET, alias="PrivateIpAddress")
    """The private IPv4 address assigned to the instance."""

    public_ip_address: Optional[str] = Field(default=UNSET, alias="PublicIpAddress")
    """The public IPv4 address, or the Carrier IP address assigned to the instance, if applicable. A Carrier IP address
    only applies to an instance launched in a subnet associated with a Wavelength Zone."""


class InstanceDict(TypedDict):
    architecture: NotRequired[ArchitectureOrStr]
    block_device_mappings: NotRequired[list[InstanceBlockDeviceMappingDict]]
    client_token: NotRequired[str]
    ebs_optimized: NotRequired[bool]
    ena_support: NotRequired[bool]
    hypervisor: NotRequired[HypervisorAmazonElasticComputeCloudInstancesApiOrStr]
    iam_instance_profile: NotRequired[IamInstanceProfileDict]
    instance_lifecycle: NotRequired[InstanceLifecycleOrStr]
    elastic_gpu_associations: NotRequired[list[ElasticGpuAssociationDict]]
    elastic_inference_accelerator_associations: NotRequired[list[ElasticInferenceAcceleratorAssociationDict]]
    network_interfaces: NotRequired[list[InstanceNetworkInterfaceDict]]
    outpost_arn: NotRequired[str]
    root_device_name: NotRequired[str]
    root_device_type: NotRequired[RootDeviceTypeAmazonElasticComputeCloudInstancesApiOrStr]
    security_groups: NotRequired[list[GroupIdentifierDict]]
    source_dest_check: NotRequired[bool]
    spot_instance_request_id: NotRequired[str]
    sriov_net_support: NotRequired[str]
    state_reason: NotRequired[StateReasonDict]
    tags: NotRequired[list[TagModelDict]]
    virtualization_type: NotRequired[VirtualizationTypeAmazonElasticComputeCloudInstancesApiOrStr]
    cpu_options: NotRequired[CpuOptionsDict]
    capacity_block_id: NotRequired[str]
    capacity_reservation_id: NotRequired[str]
    capacity_reservation_specification: NotRequired[CapacityReservationSpecificationResponseDict]
    hibernation_options: NotRequired[HibernationOptionsDict]
    licenses: NotRequired[list[LicenseConfigurationDict]]
    metadata_options: NotRequired[InstanceMetadataOptionsResponseDict]
    enclave_options: NotRequired[EnclaveOptionsDict]
    boot_mode: NotRequired[BootModeAmazonElasticComputeCloudInstancesApiOrStr]
    platform_details: NotRequired[str]
    usage_operation: NotRequired[str]
    usage_operation_update_time: NotRequired[RFC3339DateTime]
    private_dns_name_options: NotRequired[PrivateDnsNameOptionsResponseDict]
    ipv6_address: NotRequired[str]
    tpm_support: NotRequired[str]
    maintenance_options: NotRequired[InstanceMaintenanceOptionsDict]
    current_instance_boot_mode: NotRequired[CurrentInstanceBootModeOrStr]
    network_performance_options: NotRequired[InstanceNetworkPerformanceOptionsDict]
    operator: NotRequired[OperatorResponseDict]
    secondary_interfaces: NotRequired[list[InstanceSecondaryInterfaceDict]]
    instance_id: NotRequired[str]
    image_id: NotRequired[str]
    state: NotRequired[InstanceStateDict]
    private_dns_name: NotRequired[str]
    public_dns_name: NotRequired[str]
    state_transition_reason: NotRequired[str]
    key_name: NotRequired[str]
    ami_launch_index: NotRequired[int]
    product_codes: NotRequired[list[ProductCodeDict]]
    instance_type: NotRequired[InstanceTypeVariantZyktkeOrStr]
    launch_time: NotRequired[RFC3339DateTime]
    placement: NotRequired[PlacementDict]
    kernel_id: NotRequired[str]
    ramdisk_id: NotRequired[str]
    platform: NotRequired[PlatformInstanceOrStr]
    monitoring: NotRequired[MonitoringDict]
    subnet_id: NotRequired[str]
    vpc_id: NotRequired[str]
    private_ip_address: NotRequired[str]
    public_ip_address: NotRequired[str]
