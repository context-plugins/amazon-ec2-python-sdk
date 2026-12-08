from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .credit_specification_request import CreditSpecificationRequest, CreditSpecificationRequestDict
from .elastic_gpu_specification import ElasticGpuSpecification, ElasticGpuSpecificationDict
from .enums.instance_initiated_shutdown_behavior_variant_tfjxcl import (
    InstanceInitiatedShutdownBehaviorVariantTfjxclOrStr,
)
from .enums.instance_type_amazon_elastic_compute_cloud_launch_template_version_api import (
    InstanceTypeAmazonElasticComputeCloudLaunchTemplateVersionApiOrStr,
)
from .instance_requirements_request import InstanceRequirementsRequest, InstanceRequirementsRequestDict
from .launch_template_block_device_mapping_request import (
    LaunchTemplateBlockDeviceMappingRequest,
    LaunchTemplateBlockDeviceMappingRequestDict,
)
from .launch_template_capacity_reservation_specification_request import (
    LaunchTemplateCapacityReservationSpecificationRequest,
    LaunchTemplateCapacityReservationSpecificationRequestDict,
)
from .launch_template_cpu_options_request import LaunchTemplateCpuOptionsRequest, LaunchTemplateCpuOptionsRequestDict
from .launch_template_elastic_inference_accelerator import (
    LaunchTemplateElasticInferenceAccelerator,
    LaunchTemplateElasticInferenceAcceleratorDict,
)
from .launch_template_enclave_options_request import (
    LaunchTemplateEnclaveOptionsRequest,
    LaunchTemplateEnclaveOptionsRequestDict,
)
from .launch_template_hibernation_options_request import (
    LaunchTemplateHibernationOptionsRequest,
    LaunchTemplateHibernationOptionsRequestDict,
)
from .launch_template_iam_instance_profile_specification_request import (
    LaunchTemplateIamInstanceProfileSpecificationRequest,
    LaunchTemplateIamInstanceProfileSpecificationRequestDict,
)
from .launch_template_instance_maintenance_options_request import (
    LaunchTemplateInstanceMaintenanceOptionsRequest,
    LaunchTemplateInstanceMaintenanceOptionsRequestDict,
)
from .launch_template_instance_market_options_request import (
    LaunchTemplateInstanceMarketOptionsRequest,
    LaunchTemplateInstanceMarketOptionsRequestDict,
)
from .launch_template_instance_metadata_options_request import (
    LaunchTemplateInstanceMetadataOptionsRequest,
    LaunchTemplateInstanceMetadataOptionsRequestDict,
)
from .launch_template_instance_network_interface_specification_request import (
    LaunchTemplateInstanceNetworkInterfaceSpecificationRequest,
    LaunchTemplateInstanceNetworkInterfaceSpecificationRequestDict,
)
from .launch_template_instance_secondary_interface_specification_request import (
    LaunchTemplateInstanceSecondaryInterfaceSpecificationRequest,
    LaunchTemplateInstanceSecondaryInterfaceSpecificationRequestDict,
)
from .launch_template_license_configuration_request import (
    LaunchTemplateLicenseConfigurationRequest,
    LaunchTemplateLicenseConfigurationRequestDict,
)
from .launch_template_network_performance_options_request import (
    LaunchTemplateNetworkPerformanceOptionsRequest,
    LaunchTemplateNetworkPerformanceOptionsRequestDict,
)
from .launch_template_placement_request import LaunchTemplatePlacementRequest, LaunchTemplatePlacementRequestDict
from .launch_template_private_dns_name_options_request import (
    LaunchTemplatePrivateDnsNameOptionsRequest,
    LaunchTemplatePrivateDnsNameOptionsRequestDict,
)
from .launch_template_tag_specification_request import (
    LaunchTemplateTagSpecificationRequest,
    LaunchTemplateTagSpecificationRequestDict,
)
from .launch_templates_monitoring_request import LaunchTemplatesMonitoringRequest, LaunchTemplatesMonitoringRequestDict
from .operator_request import OperatorRequest, OperatorRequestDict


class RequestLaunchTemplateData(SdkBaseModel):
    kernel_id: Optional[str] = Field(default=UNSET, alias="KernelId")
    """The ID of the kernel. We recommend that you use PV-GRUB instead of kernels and RAM disks. For more information,
    see User provided kernels in the Amazon Linux 2 User Guide."""

    ebs_optimized: Optional[bool] = Field(default=UNSET, alias="EbsOptimized")
    """Indicates whether the instance is optimized for Amazon EBS I/O. This optimization provides dedicated throughput
    to Amazon EBS and an optimized configuration stack to provide optimal Amazon EBS I/O performance. This optimization
    isn't available with all instance types. Additional usage charges apply when using an EBS-optimized instance."""

    iam_instance_profile: Optional[LaunchTemplateIamInstanceProfileSpecificationRequest] = Field(
        default=UNSET, alias="IamInstanceProfile"
    )
    block_device_mappings: Optional[list[LaunchTemplateBlockDeviceMappingRequest]] = Field(
        default=UNSET, alias="BlockDeviceMappings"
    )
    """The block device mapping."""

    network_interfaces: Optional[list[LaunchTemplateInstanceNetworkInterfaceSpecificationRequest]] = Field(
        default=UNSET, alias="NetworkInterfaces"
    )
    """The network interfaces for the instance."""

    image_id: Optional[str] = Field(default=UNSET, alias="ImageId")
    """The ID of the AMI in the format ami-0ac394d6a3example. Alternatively, you can specify a Systems Manager
    parameter, using one of the following formats. The Systems Manager parameter will resolve to an AMI ID on launch. To
    reference a public parameter: resolve:ssm:public-parameter To reference a parameter stored in the same account:
    resolve:ssm:parameter-name resolve:ssm:parameter-name:version-number resolve:ssm:parameter-name:label To reference a
    parameter shared from another Amazon Web Services account: resolve:ssm:parameter-ARN
    resolve:ssm:parameter-ARN:version-number resolve:ssm:parameter-AR"""

    instance_type: Optional[InstanceTypeAmazonElasticComputeCloudLaunchTemplateVersionApiOrStr] = Field(
        default=UNSET, alias="InstanceType"
    )
    """The instance type. For more information, see Amazon EC2 instance types in the Amazon EC2 User Guide. If you
    specify InstanceType, you can't specify InstanceRequirements."""

    key_name: Optional[str] = Field(default=UNSET, alias="KeyName")
    """The name of the key pair. You can create a key pair using CreateKeyPair or ImportKeyPair. If you do not specify a
    key pair, you can't connect to the instance unless you choose an AMI that is configured to allow users another way
    to log in."""

    monitoring: Optional[LaunchTemplatesMonitoringRequest] = Field(default=UNSET, alias="Monitoring")
    placement: Optional[LaunchTemplatePlacementRequest] = Field(default=UNSET, alias="Placement")
    ram_disk_id: Optional[str] = Field(default=UNSET, alias="RamDiskId")
    """The ID of the RAM disk. We recommend that you use PV-GRUB instead of kernels and RAM disks. For more information,
    see User provided kernels in the Amazon EC2 User Guide."""

    disable_api_termination: Optional[bool] = Field(default=UNSET, alias="DisableApiTermination")
    """Indicates whether termination protection is enabled for the instance. The default is false, which means that you
    can terminate the instance using the Amazon EC2 console, command line tools, or API. You can enable termination
    protection when you launch an instance, while the instance is running, or while the instance is stopped."""

    instance_initiated_shutdown_behavior: Optional[InstanceInitiatedShutdownBehaviorVariantTfjxclOrStr] = Field(
        default=UNSET, alias="InstanceInitiatedShutdownBehavior"
    )
    """Indicates whether an instance stops or terminates when you initiate shutdown from the instance (using the
    operating system command for system shutdown). Default: stop"""

    user_data: Optional[str] = Field(default=UNSET, alias="UserData")
    """The user data to make available to the instance. You must provide base64-encoded text. User data is limited to 16
    KB. For more information, see Run commands when you launch an EC2 instance with user data input in the Amazon EC2
    User Guide. If you are creating the launch template for use with Batch, the user data must be provided in the MIME
    multi-part archive format. For more information, see Amazon EC2 user data in launch templates in the Batch User
    Guide."""

    tag_specifications: Optional[list[LaunchTemplateTagSpecificationRequest]] = Field(
        default=UNSET, alias="TagSpecifications"
    )
    """The tags to apply to the resources that are created during instance launch. These tags are not applied to the
    launch template."""

    elastic_gpu_specifications: Optional[list[ElasticGpuSpecification]] = Field(
        default=UNSET, alias="ElasticGpuSpecifications"
    )
    """Deprecated. Amazon Elastic Graphics reached end of life on January 8, 2024."""

    elastic_inference_accelerators: Optional[list[LaunchTemplateElasticInferenceAccelerator]] = Field(
        default=UNSET, alias="ElasticInferenceAccelerators"
    )
    """Amazon Elastic Inference is no longer available. An elastic inference accelerator to associate with the instance.
    Elastic inference accelerators are a resource you can attach to your Amazon EC2 instances to accelerate your Deep
    Learning (DL) inference workloads. You cannot specify accelerators from different generations in the same
    request."""

    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroupIds")
    """The IDs of the security groups. If you specify a network interface, you must specify any security groups as part
    of the network interface instead of using this parameter."""

    security_groups: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroups")
    """The names of the security groups. For a nondefault VPC, you must use security group IDs instead. If you specify a
    network interface, you must specify any security groups as part of the network interface instead of using this
    parameter."""

    instance_market_options: Optional[LaunchTemplateInstanceMarketOptionsRequest] = Field(
        default=UNSET, alias="InstanceMarketOptions"
    )
    credit_specification: Optional[CreditSpecificationRequest] = Field(default=UNSET, alias="CreditSpecification")
    cpu_options: Optional[LaunchTemplateCpuOptionsRequest] = Field(default=UNSET, alias="CpuOptions")
    capacity_reservation_specification: Optional[LaunchTemplateCapacityReservationSpecificationRequest] = Field(
        default=UNSET, alias="CapacityReservationSpecification"
    )
    license_specifications: Optional[list[LaunchTemplateLicenseConfigurationRequest]] = Field(
        default=UNSET, alias="LicenseSpecifications"
    )
    """The license configurations."""

    hibernation_options: Optional[LaunchTemplateHibernationOptionsRequest] = Field(
        default=UNSET, alias="HibernationOptions"
    )
    metadata_options: Optional[LaunchTemplateInstanceMetadataOptionsRequest] = Field(
        default=UNSET, alias="MetadataOptions"
    )
    enclave_options: Optional[LaunchTemplateEnclaveOptionsRequest] = Field(default=UNSET, alias="EnclaveOptions")
    instance_requirements: Optional[InstanceRequirementsRequest] = Field(default=UNSET, alias="InstanceRequirements")
    private_dns_name_options: Optional[LaunchTemplatePrivateDnsNameOptionsRequest] = Field(
        default=UNSET, alias="PrivateDnsNameOptions"
    )
    maintenance_options: Optional[LaunchTemplateInstanceMaintenanceOptionsRequest] = Field(
        default=UNSET, alias="MaintenanceOptions"
    )
    disable_api_stop: Optional[bool] = Field(default=UNSET, alias="DisableApiStop")
    """Indicates whether to enable the instance for stop protection. For more information, see Enable stop protection
    for your EC2 instances in the Amazon EC2 User Guide."""

    operator: Optional[OperatorRequest] = Field(default=UNSET, alias="Operator")
    network_performance_options: Optional[LaunchTemplateNetworkPerformanceOptionsRequest] = Field(
        default=UNSET, alias="NetworkPerformanceOptions"
    )
    secondary_interfaces: Optional[list[LaunchTemplateInstanceSecondaryInterfaceSpecificationRequest]] = Field(
        default=UNSET, alias="SecondaryInterfaces"
    )
    """The secondary interfaces to associate with instances launched from the template."""


class RequestLaunchTemplateDataDict(TypedDict):
    kernel_id: NotRequired[str]
    ebs_optimized: NotRequired[bool]
    iam_instance_profile: NotRequired[LaunchTemplateIamInstanceProfileSpecificationRequestDict]
    block_device_mappings: NotRequired[list[LaunchTemplateBlockDeviceMappingRequestDict]]
    network_interfaces: NotRequired[list[LaunchTemplateInstanceNetworkInterfaceSpecificationRequestDict]]
    image_id: NotRequired[str]
    instance_type: NotRequired[InstanceTypeAmazonElasticComputeCloudLaunchTemplateVersionApiOrStr]
    key_name: NotRequired[str]
    monitoring: NotRequired[LaunchTemplatesMonitoringRequestDict]
    placement: NotRequired[LaunchTemplatePlacementRequestDict]
    ram_disk_id: NotRequired[str]
    disable_api_termination: NotRequired[bool]
    instance_initiated_shutdown_behavior: NotRequired[InstanceInitiatedShutdownBehaviorVariantTfjxclOrStr]
    user_data: NotRequired[str]
    tag_specifications: NotRequired[list[LaunchTemplateTagSpecificationRequestDict]]
    elastic_gpu_specifications: NotRequired[list[ElasticGpuSpecificationDict]]
    elastic_inference_accelerators: NotRequired[list[LaunchTemplateElasticInferenceAcceleratorDict]]
    security_group_ids: NotRequired[list[str]]
    security_groups: NotRequired[list[str]]
    instance_market_options: NotRequired[LaunchTemplateInstanceMarketOptionsRequestDict]
    credit_specification: NotRequired[CreditSpecificationRequestDict]
    cpu_options: NotRequired[LaunchTemplateCpuOptionsRequestDict]
    capacity_reservation_specification: NotRequired[LaunchTemplateCapacityReservationSpecificationRequestDict]
    license_specifications: NotRequired[list[LaunchTemplateLicenseConfigurationRequestDict]]
    hibernation_options: NotRequired[LaunchTemplateHibernationOptionsRequestDict]
    metadata_options: NotRequired[LaunchTemplateInstanceMetadataOptionsRequestDict]
    enclave_options: NotRequired[LaunchTemplateEnclaveOptionsRequestDict]
    instance_requirements: NotRequired[InstanceRequirementsRequestDict]
    private_dns_name_options: NotRequired[LaunchTemplatePrivateDnsNameOptionsRequestDict]
    maintenance_options: NotRequired[LaunchTemplateInstanceMaintenanceOptionsRequestDict]
    disable_api_stop: NotRequired[bool]
    operator: NotRequired[OperatorRequestDict]
    network_performance_options: NotRequired[LaunchTemplateNetworkPerformanceOptionsRequestDict]
    secondary_interfaces: NotRequired[list[LaunchTemplateInstanceSecondaryInterfaceSpecificationRequestDict]]
