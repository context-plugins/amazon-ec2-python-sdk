from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .block_device_mapping import BlockDeviceMapping, BlockDeviceMappingDict
from .enums.architecture_variant_dryvnq import ArchitectureVariantDryvnqOrStr
from .enums.boot_mode_variant_enkyxs import BootModeVariantEnkyxsOrStr
from .enums.imds_support_variant_rznsyo import ImdsSupportVariantRznsyoOrStr
from .enums.tpm_support_variant_auxydo import TpmSupportVariantAuxydoOrStr
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionRegisterImageRequest(SdkBaseModel):
    action: Literal["RegisterImage"] = Field(default="RegisterImage", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    image_location: Optional[str] = Field(default=UNSET, alias="ImageLocation")
    """The full path to your AMI manifest in Amazon S3 storage. The specified bucket must have the aws-exec-read canned
    access control list (ACL) to ensure that it can be accessed by Amazon EC2. For more information, see Canned ACL in
    the Amazon S3 Service Developer Guide."""

    billing_products: Optional[list[str]] = Field(default=UNSET, alias="BillingProducts")
    """The billing product codes. Your account must be authorized to specify billing product codes. If your account is
    not authorized to specify billing product codes, you can publish AMIs that include billable software and list them
    on the Amazon Web Services Marketplace. You must first register as a seller on the Amazon Web Services Marketplace.
    For more information, see Getting started as an Amazon Web Services Marketplace seller and AMI-based products in
    Amazon Web Services Marketplace in the Amazon Web Services Marketplace Seller Guide."""

    boot_mode: Optional[BootModeVariantEnkyxsOrStr] = Field(default=UNSET, alias="BootMode")
    """The boot mode of the AMI. A value of uefi-preferred indicates that the AMI supports both UEFI and Legacy BIOS.
    The operating system contained in the AMI must be configured to support the specified boot mode. For more
    information, see Instance launch behavior with Amazon EC2 boot modes in the Amazon EC2 User Guide."""

    tpm_support: Optional[TpmSupportVariantAuxydoOrStr] = Field(default=UNSET, alias="TpmSupport")
    """Set to v2.0 to enable Trusted Platform Module (TPM) support. For more information, see NitroTPM in the Amazon EC2
    User Guide."""

    uefi_data: Optional[str] = Field(default=UNSET, alias="UefiData")
    """Base64 representation of the non-volatile UEFI variable store. To retrieve the UEFI data, use the
    GetInstanceUefiData command. You can inspect and modify the UEFI data by using the python-uefivars tool on GitHub.
    For more information, see UEFI Secure Boot for Amazon EC2 instances in the Amazon EC2 User Guide."""

    imds_support: Optional[ImdsSupportVariantRznsyoOrStr] = Field(default=UNSET, alias="ImdsSupport")
    """Set to v2.0 to indicate that IMDSv2 is specified in the AMI. Instances launched from this AMI will have
    HttpTokens automatically set to required so that, by default, the instance requires that IMDSv2 is used when
    requesting instance metadata. In addition, HttpPutResponseHopLimit is set to 2. For more information, see Configure
    the AMI in the Amazon EC2 User Guide. If you set the value to v2.0, make sure that your AMI software can support
    IMDSv2."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply to the AMI. To tag the AMI, the value for ResourceType must be image. If you specify another
    value for ResourceType, the request fails. To tag an AMI after it has been registered, see CreateTags."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    name: str = Field(alias="Name")
    """A name for your AMI. Constraints: 3-128 alphanumeric characters, parentheses (()), square brackets ([]), spaces (
    ), periods (.), slashes (/), dashes (-), single quotes ('), at-signs (@), or underscores(_)"""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for your AMI."""

    architecture: Optional[ArchitectureVariantDryvnqOrStr] = Field(default=UNSET, alias="Architecture")
    """The architecture of the AMI. Default: For Amazon EBS-backed AMIs, i386. For instance store-backed AMIs, the
    architecture specified in the manifest file."""

    kernel_id: Optional[str] = Field(default=UNSET, alias="KernelId")
    """The ID of the kernel."""

    ramdisk_id: Optional[str] = Field(default=UNSET, alias="RamdiskId")
    """The ID of the RAM disk."""

    root_device_name: Optional[str] = Field(default=UNSET, alias="RootDeviceName")
    """The device name of the root device volume (for example, /dev/sda1)."""

    block_device_mappings: Optional[list[BlockDeviceMapping]] = Field(default=UNSET, alias="BlockDeviceMappings")
    """The block device mapping entries. If you specify an Amazon EBS volume using the ID of an Amazon EBS snapshot, you
    can't specify the encryption state of the volume. If you create an AMI on an Outpost, then all backing snapshots
    must be on the same Outpost or in the Region of that Outpost. AMIs on an Outpost that include local snapshots can be
    used to launch instances on the same Outpost only. For more information, Create AMIs from local snapshots in the
    Amazon EBS User Guide."""

    virtualization_type: Optional[str] = Field(default=UNSET, alias="VirtualizationType")
    """The type of virtualization (hvm | paravirtual). Default: paravirtual"""

    sriov_net_support: Optional[str] = Field(default=UNSET, alias="SriovNetSupport")
    """Set to simple to enable enhanced networking with the Intel 82599 Virtual Function interface for the AMI and any
    instances that you launch from the AMI. There is no way to disable sriovNetSupport at this time. This option is
    supported only for HVM AMIs. Specifying this option with a PV AMI can make instances launched from the AMI
    unreachable."""

    ena_support: Optional[bool] = Field(default=UNSET, alias="EnaSupport")
    """Set to true to enable enhanced networking with ENA for the AMI and any instances that you launch from the AMI.
    This option is supported only for HVM AMIs. Specifying this option with a PV AMI can make instances launched from
    the AMI unreachable."""


class ActionRegisterImageRequestDict(TypedDict):
    action: Literal["RegisterImage"]
    version: Literal["2016-11-15"]
    image_location: NotRequired[str]
    billing_products: NotRequired[list[str]]
    boot_mode: NotRequired[BootModeVariantEnkyxsOrStr]
    tpm_support: NotRequired[TpmSupportVariantAuxydoOrStr]
    uefi_data: NotRequired[str]
    imds_support: NotRequired[ImdsSupportVariantRznsyoOrStr]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    dry_run: NotRequired[bool]
    name: str
    description: NotRequired[str]
    architecture: NotRequired[ArchitectureVariantDryvnqOrStr]
    kernel_id: NotRequired[str]
    ramdisk_id: NotRequired[str]
    root_device_name: NotRequired[str]
    block_device_mappings: NotRequired[list[BlockDeviceMappingDict]]
    virtualization_type: NotRequired[str]
    sriov_net_support: NotRequired[str]
    ena_support: NotRequired[bool]
