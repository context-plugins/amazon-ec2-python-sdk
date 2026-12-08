from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .block_device_mapping import BlockDeviceMapping, BlockDeviceMappingDict
from .enums.architecture import ArchitectureOrStr
from .enums.boot_mode import BootModeOrStr
from .enums.hypervisor import HypervisorOrStr
from .enums.image_type import ImageTypeOrStr
from .enums.imds_support import ImdsSupportOrStr
from .enums.platform import PlatformOrStr
from .enums.root_device_type import RootDeviceTypeOrStr
from .enums.state import StateOrStr
from .enums.tpm_support import TpmSupportOrStr
from .enums.virtualization_type import VirtualizationTypeOrStr
from .image_watermark import ImageWatermark, ImageWatermarkDict
from .instance_type_specification import InstanceTypeSpecification, InstanceTypeSpecificationDict
from .product_code import ProductCode, ProductCodeDict
from .scan_results import ScanResults, ScanResultsDict
from .state_reason import StateReason, StateReasonDict
from .tag_model import TagModel, TagModelDict


class Image(SdkBaseModel):
    platform_details: Optional[str] = Field(default=UNSET, alias="PlatformDetails")
    """The platform details associated with the billing code of the AMI. For more information, see Understand AMI
    billing information in the Amazon EC2 User Guide."""

    usage_operation: Optional[str] = Field(default=UNSET, alias="UsageOperation")
    """The operation of the Amazon EC2 instance and the billing code that is associated with the AMI. usageOperation
    corresponds to the lineitem/Operation column on your Amazon Web Services Cost and Usage Report and in the Amazon Web
    Services Price List API. You can view these fields on the Instances or AMIs pages in the Amazon EC2 console, or in
    the responses that are returned by the DescribeImages command in the Amazon EC2 API, or the describe-images command
    in the CLI."""

    block_device_mappings: Optional[list[BlockDeviceMapping]] = Field(default=UNSET, alias="BlockDeviceMappings")
    """Any block device mapping entries."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the AMI that was provided during image creation."""

    ena_support: Optional[bool] = Field(default=UNSET, alias="EnaSupport")
    """Specifies whether enhanced networking with ENA is enabled."""

    hypervisor: Optional[HypervisorOrStr] = Field(default=UNSET, alias="Hypervisor")
    """The hypervisor type of the image. Only xen is supported. ovm is not supported."""

    image_owner_alias: Optional[str] = Field(default=UNSET, alias="ImageOwnerAlias")
    """The owner alias (amazon | aws-backup-vault | aws-marketplace)."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the AMI that was provided during image creation."""

    root_device_name: Optional[str] = Field(default=UNSET, alias="RootDeviceName")
    """The device name of the root device volume (for example, /dev/sda1)."""

    root_device_type: Optional[RootDeviceTypeOrStr] = Field(default=UNSET, alias="RootDeviceType")
    """The type of root device used by the AMI. The AMI can use an Amazon EBS volume or an instance store volume."""

    sriov_net_support: Optional[str] = Field(default=UNSET, alias="SriovNetSupport")
    """Specifies whether enhanced networking with the Intel 82599 Virtual Function interface is enabled."""

    state_reason: Optional[StateReason] = Field(default=UNSET, alias="StateReason")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Any tags assigned to the image."""

    virtualization_type: Optional[VirtualizationTypeOrStr] = Field(default=UNSET, alias="VirtualizationType")
    """The type of virtualization of the AMI."""

    boot_mode: Optional[BootModeOrStr] = Field(default=UNSET, alias="BootMode")
    """The boot mode of the image. For more information, see Instance launch behavior with Amazon EC2 boot modes in the
    Amazon EC2 User Guide."""

    tpm_support: Optional[TpmSupportOrStr] = Field(default=UNSET, alias="TpmSupport")
    """If the image is configured for NitroTPM support, the value is v2.0. For more information, see NitroTPM in the
    Amazon EC2 User Guide."""

    deprecation_time: Optional[str] = Field(default=UNSET, alias="DeprecationTime")
    """The date and time to deprecate the AMI, in UTC, in the following format: YYYY-MM-DDTHH:MM:SSZ. If you specified a
    value for seconds, Amazon EC2 rounds the seconds to the nearest minute."""

    imds_support: Optional[ImdsSupportOrStr] = Field(default=UNSET, alias="ImdsSupport")
    """If v2.0, it indicates that IMDSv2 is specified in the AMI. Instances launched from this AMI will have HttpTokens
    automatically set to required so that, by default, the instance requires that IMDSv2 is used when requesting
    instance metadata. In addition, HttpPutResponseHopLimit is set to 2. For more information, see Configure the AMI in
    the Amazon EC2 User Guide."""

    source_instance_id: Optional[str] = Field(default=UNSET, alias="SourceInstanceId")
    """The ID of the instance that the AMI was created from if the AMI was created using CreateImage. This field only
    appears if the AMI was created using CreateImage."""

    deregistration_protection: Optional[str] = Field(default=UNSET, alias="DeregistrationProtection")
    """Indicates whether deregistration protection is enabled for the AMI."""

    last_launched_time: Optional[str] = Field(default=UNSET, alias="LastLaunchedTime")
    """The date and time, in ISO 8601 date-time format, when the AMI was last used to launch an EC2 instance. When the
    AMI is used to launch an instance, there is a 24-hour delay before that usage is reported. lastLaunchedTime data is
    available starting April 2017."""

    image_allowed: Optional[bool] = Field(default=UNSET, alias="ImageAllowed")
    """If true, the AMI satisfies the criteria for Allowed AMIs and can be discovered and used in the account. If false
    and Allowed AMIs is set to enabled, the AMI can't be discovered or used in the account. If false and Allowed AMIs is
    set to audit-mode, the AMI can be discovered and used in the account. For more information, see Control the
    discovery and use of AMIs in Amazon EC2 with Allowed AMIs in Amazon EC2 User Guide."""

    source_image_id: Optional[str] = Field(default=UNSET, alias="SourceImageId")
    """The ID of the source AMI from which the AMI was created."""

    source_image_region: Optional[str] = Field(default=UNSET, alias="SourceImageRegion")
    """The Region of the source AMI."""

    free_tier_eligible: Optional[bool] = Field(default=UNSET, alias="FreeTierEligible")
    """Indicates whether the image is eligible for Amazon Web Services Free Tier. If true, the AMI is eligible for Free
    Tier and can be used to launch instances under the Free Tier limits. If false, the AMI is not eligible for Free
    Tier."""

    public_ssm_parameter_name: Optional[str] = Field(default=UNSET, alias="PublicSsmParameterName")
    """The name of the public Systems Manager parameter that resolves to this AMI, under the aws/service/ namespace."""

    image_watermarks: Optional[list[ImageWatermark]] = Field(default=UNSET, alias="ImageWatermarks")
    """The watermarks attached to the AMI."""

    scan_results: Optional[ScanResults] = Field(default=UNSET, alias="ScanResults")
    instance_type_specification: Optional[InstanceTypeSpecification] = Field(
        default=UNSET, alias="InstanceTypeSpecification"
    )
    image_id: Optional[str] = Field(default=UNSET, alias="ImageId")
    """The ID of the AMI."""

    image_location: Optional[str] = Field(default=UNSET, alias="ImageLocation")
    """The location of the AMI."""

    state: Optional[StateOrStr] = Field(default=UNSET, alias="State")
    """The current state of the AMI. If the state is available, the image is successfully registered and can be used to
    launch an instance."""

    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The ID of the Amazon Web Services account that owns the image."""

    creation_date: Optional[str] = Field(default=UNSET, alias="CreationDate")
    """The date and time the image was created."""

    public: Optional[bool] = Field(default=UNSET, alias="Public")
    """Indicates whether the image has public launch permissions. The value is true if this image has public launch
    permissions or false if it has only implicit and explicit launch permissions."""

    product_codes: Optional[list[ProductCode]] = Field(default=UNSET, alias="ProductCodes")
    """Any product codes associated with the AMI."""

    architecture: Optional[ArchitectureOrStr] = Field(default=UNSET, alias="Architecture")
    """The architecture of the image."""

    image_type: Optional[ImageTypeOrStr] = Field(default=UNSET, alias="ImageType")
    """The type of image."""

    kernel_id: Optional[str] = Field(default=UNSET, alias="KernelId")
    """The kernel associated with the image, if any. Only applicable for machine images."""

    ramdisk_id: Optional[str] = Field(default=UNSET, alias="RamdiskId")
    """The RAM disk associated with the image, if any. Only applicable for machine images."""

    platform: Optional[PlatformOrStr] = Field(default=UNSET, alias="Platform")
    """This value is set to windows for Windows AMIs; otherwise, it is blank."""


class ImageDict(TypedDict):
    platform_details: NotRequired[str]
    usage_operation: NotRequired[str]
    block_device_mappings: NotRequired[list[BlockDeviceMappingDict]]
    description: NotRequired[str]
    ena_support: NotRequired[bool]
    hypervisor: NotRequired[HypervisorOrStr]
    image_owner_alias: NotRequired[str]
    name: NotRequired[str]
    root_device_name: NotRequired[str]
    root_device_type: NotRequired[RootDeviceTypeOrStr]
    sriov_net_support: NotRequired[str]
    state_reason: NotRequired[StateReasonDict]
    tags: NotRequired[list[TagModelDict]]
    virtualization_type: NotRequired[VirtualizationTypeOrStr]
    boot_mode: NotRequired[BootModeOrStr]
    tpm_support: NotRequired[TpmSupportOrStr]
    deprecation_time: NotRequired[str]
    imds_support: NotRequired[ImdsSupportOrStr]
    source_instance_id: NotRequired[str]
    deregistration_protection: NotRequired[str]
    last_launched_time: NotRequired[str]
    image_allowed: NotRequired[bool]
    source_image_id: NotRequired[str]
    source_image_region: NotRequired[str]
    free_tier_eligible: NotRequired[bool]
    public_ssm_parameter_name: NotRequired[str]
    image_watermarks: NotRequired[list[ImageWatermarkDict]]
    scan_results: NotRequired[ScanResultsDict]
    instance_type_specification: NotRequired[InstanceTypeSpecificationDict]
    image_id: NotRequired[str]
    image_location: NotRequired[str]
    state: NotRequired[StateOrStr]
    owner_id: NotRequired[str]
    creation_date: NotRequired[str]
    public: NotRequired[bool]
    product_codes: NotRequired[list[ProductCodeDict]]
    architecture: NotRequired[ArchitectureOrStr]
    image_type: NotRequired[ImageTypeOrStr]
    kernel_id: NotRequired[str]
    ramdisk_id: NotRequired[str]
    platform: NotRequired[PlatformOrStr]
