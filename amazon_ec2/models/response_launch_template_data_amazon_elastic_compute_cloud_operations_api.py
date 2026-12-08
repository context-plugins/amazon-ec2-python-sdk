from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .credit_specification import CreditSpecification, CreditSpecificationDict
from .elastic_gpu_specification_response import ElasticGpuSpecificationResponse, ElasticGpuSpecificationResponseDict
from .enums.instance_initiated_shutdown_behavior import InstanceInitiatedShutdownBehaviorOrStr
from .enums.instance_type_variant_zyktke import InstanceTypeVariantZyktkeOrStr
from .instance_requirements import InstanceRequirements, InstanceRequirementsDict
from .launch_template_block_device_mapping import LaunchTemplateBlockDeviceMapping, LaunchTemplateBlockDeviceMappingDict
from .launch_template_capacity_reservation_specification_response import (
    LaunchTemplateCapacityReservationSpecificationResponse,
    LaunchTemplateCapacityReservationSpecificationResponseDict,
)
from .launch_template_cpu_options_amazon_elastic_compute_cloud_operations_api import (
    LaunchTemplateCpuOptionsAmazonElasticComputeCloudOperationsApi,
    LaunchTemplateCpuOptionsAmazonElasticComputeCloudOperationsApiDict,
)
from .launch_template_elastic_inference_accelerator_response import (
    LaunchTemplateElasticInferenceAcceleratorResponse,
    LaunchTemplateElasticInferenceAcceleratorResponseDict,
)
from .launch_template_enclave_options import LaunchTemplateEnclaveOptions, LaunchTemplateEnclaveOptionsDict
from .launch_template_hibernation_options import LaunchTemplateHibernationOptions, LaunchTemplateHibernationOptionsDict
from .launch_template_iam_instance_profile_specification import (
    LaunchTemplateIamInstanceProfileSpecification,
    LaunchTemplateIamInstanceProfileSpecificationDict,
)
from .launch_template_instance_maintenance_options import (
    LaunchTemplateInstanceMaintenanceOptions,
    LaunchTemplateInstanceMaintenanceOptionsDict,
)
from .launch_template_instance_market_options_amazon_elastic_compute_cloud_operations_api import (
    LaunchTemplateInstanceMarketOptionsAmazonElasticComputeCloudOperationsApi,
    LaunchTemplateInstanceMarketOptionsAmazonElasticComputeCloudOperationsApiDict,
)
from .launch_template_instance_metadata_options_amazon_elastic_compute_cloud_operations_api import (
    LaunchTemplateInstanceMetadataOptionsAmazonElasticComputeCloudOperationsApi,
    LaunchTemplateInstanceMetadataOptionsAmazonElasticComputeCloudOperationsApiDict,
)
from .launch_template_instance_network_interface_specification import (
    LaunchTemplateInstanceNetworkInterfaceSpecification,
    LaunchTemplateInstanceNetworkInterfaceSpecificationDict,
)
from .launch_template_instance_secondary_interface_specification_amazon_elastic_compute_cloud_operations_api import (
    LaunchTemplateInstanceSecondaryInterfaceSpecificationAmazonElasticComputeCloudOperationsApi,
    LaunchTemplateInstanceSecondaryInterfaceSpecificationAmazonElasticComputeCloudOperationsApiDict,
)
from .launch_template_license_configuration import (
    LaunchTemplateLicenseConfiguration,
    LaunchTemplateLicenseConfigurationDict,
)
from .launch_template_network_performance_options import (
    LaunchTemplateNetworkPerformanceOptions,
    LaunchTemplateNetworkPerformanceOptionsDict,
)
from .launch_template_placement_amazon_elastic_compute_cloud_operations_api import (
    LaunchTemplatePlacementAmazonElasticComputeCloudOperationsApi,
    LaunchTemplatePlacementAmazonElasticComputeCloudOperationsApiDict,
)
from .launch_template_private_dns_name_options import (
    LaunchTemplatePrivateDnsNameOptions,
    LaunchTemplatePrivateDnsNameOptionsDict,
)
from .launch_template_tag_specification import LaunchTemplateTagSpecification, LaunchTemplateTagSpecificationDict
from .launch_templates_monitoring import LaunchTemplatesMonitoring, LaunchTemplatesMonitoringDict
from .operator_response import OperatorResponse, OperatorResponseDict


class ResponseLaunchTemplateDataAmazonElasticComputeCloudOperationsApi(SdkBaseModel):
    kernel_id: Optional[str] = Field(default=UNSET, alias="KernelId")
    """The ID of the kernel, if applicable."""

    ebs_optimized: Optional[bool] = Field(default=UNSET, alias="EbsOptimized")
    """Indicates whether the instance is optimized for Amazon EBS I/O."""

    iam_instance_profile: Optional[LaunchTemplateIamInstanceProfileSpecification] = Field(
        default=UNSET, alias="IamInstanceProfile"
    )
    block_device_mappings: Optional[list[LaunchTemplateBlockDeviceMapping]] = Field(
        default=UNSET, alias="BlockDeviceMappings"
    )
    """The block device mappings."""

    network_interfaces: Optional[list[LaunchTemplateInstanceNetworkInterfaceSpecification]] = Field(
        default=UNSET, alias="NetworkInterfaces"
    )
    """The network interfaces."""

    image_id: Optional[str] = Field(default=UNSET, alias="ImageId")
    """The ID of the AMI or a Systems Manager parameter. The Systems Manager parameter will resolve to the ID of the AMI
    at instance launch. The value depends on what you specified in the request. The possible values are: If an AMI ID
    was specified in the request, then this is the AMI ID. If a Systems Manager parameter was specified in the request,
    and ResolveAlias was configured as true, then this is the AMI ID that the parameter is mapped to in the Parameter
    Store. If a Systems Manager parameter was specified in the request, and ResolveAlias was configured as false, then
    this is the parameter value"""

    instance_type: Optional[InstanceTypeVariantZyktkeOrStr] = Field(default=UNSET, alias="InstanceType")
    """The instance type."""

    key_name: Optional[str] = Field(default=UNSET, alias="KeyName")
    """The name of the key pair."""

    monitoring: Optional[LaunchTemplatesMonitoring] = Field(default=UNSET, alias="Monitoring")
    placement: Optional[LaunchTemplatePlacementAmazonElasticComputeCloudOperationsApi] = Field(
        default=UNSET, alias="Placement"
    )
    ram_disk_id: Optional[str] = Field(default=UNSET, alias="RamDiskId")
    """The ID of the RAM disk, if applicable."""

    disable_api_termination: Optional[bool] = Field(default=UNSET, alias="DisableApiTermination")
    """If set to true, indicates that the instance cannot be terminated using the Amazon EC2 console, command line tool,
    or API."""

    instance_initiated_shutdown_behavior: Optional[InstanceInitiatedShutdownBehaviorOrStr] = Field(
        default=UNSET, alias="InstanceInitiatedShutdownBehavior"
    )
    """Indicates whether an instance stops or terminates when you initiate shutdown from the instance (using the
    operating system command for system shutdown)."""

    user_data: Optional[str] = Field(default=UNSET, alias="UserData")
    """The user data for the instance."""

    tag_specifications: Optional[list[LaunchTemplateTagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags that are applied to the resources that are created during instance launch."""

    elastic_gpu_specifications: Optional[list[ElasticGpuSpecificationResponse]] = Field(
        default=UNSET, alias="ElasticGpuSpecifications"
    )
    """Deprecated. Amazon Elastic Graphics reached end of life on January 8, 2024."""

    elastic_inference_accelerators: Optional[list[LaunchTemplateElasticInferenceAcceleratorResponse]] = Field(
        default=UNSET, alias="ElasticInferenceAccelerators"
    )
    """Amazon Elastic Inference is no longer available. An elastic inference accelerator to associate with the instance.
    Elastic inference accelerators are a resource you can attach to your Amazon EC2 instances to accelerate your Deep
    Learning (DL) inference workloads. You cannot specify accelerators from different generations in the same
    request."""

    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroupIds")
    """The security group IDs."""

    security_groups: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroups")
    """The security group names."""

    instance_market_options: Optional[
        LaunchTemplateInstanceMarketOptionsAmazonElasticComputeCloudOperationsApi
    ] = Field(default=UNSET, alias="InstanceMarketOptions")
    credit_specification: Optional[CreditSpecification] = Field(default=UNSET, alias="CreditSpecification")
    cpu_options: Optional[LaunchTemplateCpuOptionsAmazonElasticComputeCloudOperationsApi] = Field(
        default=UNSET, alias="CpuOptions"
    )
    capacity_reservation_specification: Optional[LaunchTemplateCapacityReservationSpecificationResponse] = Field(
        default=UNSET, alias="CapacityReservationSpecification"
    )
    license_specifications: Optional[list[LaunchTemplateLicenseConfiguration]] = Field(
        default=UNSET, alias="LicenseSpecifications"
    )
    """The license configurations."""

    hibernation_options: Optional[LaunchTemplateHibernationOptions] = Field(default=UNSET, alias="HibernationOptions")
    metadata_options: Optional[LaunchTemplateInstanceMetadataOptionsAmazonElasticComputeCloudOperationsApi] = Field(
        default=UNSET, alias="MetadataOptions"
    )
    enclave_options: Optional[LaunchTemplateEnclaveOptions] = Field(default=UNSET, alias="EnclaveOptions")
    instance_requirements: Optional[InstanceRequirements] = Field(default=UNSET, alias="InstanceRequirements")
    private_dns_name_options: Optional[LaunchTemplatePrivateDnsNameOptions] = Field(
        default=UNSET, alias="PrivateDnsNameOptions"
    )
    maintenance_options: Optional[LaunchTemplateInstanceMaintenanceOptions] = Field(
        default=UNSET, alias="MaintenanceOptions"
    )
    disable_api_stop: Optional[bool] = Field(default=UNSET, alias="DisableApiStop")
    """Indicates whether the instance is enabled for stop protection. For more information, see Enable stop protection
    for your EC2 instances in the Amazon EC2 User Guide."""

    operator: Optional[OperatorResponse] = Field(default=UNSET, alias="Operator")
    network_performance_options: Optional[LaunchTemplateNetworkPerformanceOptions] = Field(
        default=UNSET, alias="NetworkPerformanceOptions"
    )
    secondary_interfaces: Optional[
        list[LaunchTemplateInstanceSecondaryInterfaceSpecificationAmazonElasticComputeCloudOperationsApi]
    ] = Field(default=UNSET, alias="SecondaryInterfaces")
    """The secondary interfaces associated with the launch template."""


class ResponseLaunchTemplateDataAmazonElasticComputeCloudOperationsApiDict(TypedDict):
    kernel_id: NotRequired[str]
    ebs_optimized: NotRequired[bool]
    iam_instance_profile: NotRequired[LaunchTemplateIamInstanceProfileSpecificationDict]
    block_device_mappings: NotRequired[list[LaunchTemplateBlockDeviceMappingDict]]
    network_interfaces: NotRequired[list[LaunchTemplateInstanceNetworkInterfaceSpecificationDict]]
    image_id: NotRequired[str]
    instance_type: NotRequired[InstanceTypeVariantZyktkeOrStr]
    key_name: NotRequired[str]
    monitoring: NotRequired[LaunchTemplatesMonitoringDict]
    placement: NotRequired[LaunchTemplatePlacementAmazonElasticComputeCloudOperationsApiDict]
    ram_disk_id: NotRequired[str]
    disable_api_termination: NotRequired[bool]
    instance_initiated_shutdown_behavior: NotRequired[InstanceInitiatedShutdownBehaviorOrStr]
    user_data: NotRequired[str]
    tag_specifications: NotRequired[list[LaunchTemplateTagSpecificationDict]]
    elastic_gpu_specifications: NotRequired[list[ElasticGpuSpecificationResponseDict]]
    elastic_inference_accelerators: NotRequired[list[LaunchTemplateElasticInferenceAcceleratorResponseDict]]
    security_group_ids: NotRequired[list[str]]
    security_groups: NotRequired[list[str]]
    instance_market_options: NotRequired[LaunchTemplateInstanceMarketOptionsAmazonElasticComputeCloudOperationsApiDict]
    credit_specification: NotRequired[CreditSpecificationDict]
    cpu_options: NotRequired[LaunchTemplateCpuOptionsAmazonElasticComputeCloudOperationsApiDict]
    capacity_reservation_specification: NotRequired[LaunchTemplateCapacityReservationSpecificationResponseDict]
    license_specifications: NotRequired[list[LaunchTemplateLicenseConfigurationDict]]
    hibernation_options: NotRequired[LaunchTemplateHibernationOptionsDict]
    metadata_options: NotRequired[LaunchTemplateInstanceMetadataOptionsAmazonElasticComputeCloudOperationsApiDict]
    enclave_options: NotRequired[LaunchTemplateEnclaveOptionsDict]
    instance_requirements: NotRequired[InstanceRequirementsDict]
    private_dns_name_options: NotRequired[LaunchTemplatePrivateDnsNameOptionsDict]
    maintenance_options: NotRequired[LaunchTemplateInstanceMaintenanceOptionsDict]
    disable_api_stop: NotRequired[bool]
    operator: NotRequired[OperatorResponseDict]
    network_performance_options: NotRequired[LaunchTemplateNetworkPerformanceOptionsDict]
    secondary_interfaces: NotRequired[
        list[LaunchTemplateInstanceSecondaryInterfaceSpecificationAmazonElasticComputeCloudOperationsApiDict]
    ]
