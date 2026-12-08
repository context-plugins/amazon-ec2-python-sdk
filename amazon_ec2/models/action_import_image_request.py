from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .client_data import ClientData, ClientDataDict
from .enums.boot_mode_variant_kqcoio import BootModeVariantKqcoioOrStr
from .image_disk_container import ImageDiskContainer, ImageDiskContainerDict
from .import_image_license_configuration_request import (
    ImportImageLicenseConfigurationRequest,
    ImportImageLicenseConfigurationRequestDict,
)
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionImportImageRequest(SdkBaseModel):
    action: Literal["ImportImage"] = Field(default="ImportImage", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    architecture: Optional[str] = Field(default=UNSET, alias="Architecture")
    """The architecture of the virtual machine. Valid values: i386 | x86_64"""

    client_data: Optional[ClientData] = Field(default=UNSET, alias="ClientData")
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """The token to enable idempotency for VM import requests."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description string for the import image task."""

    disk_containers: Optional[list[ImageDiskContainer]] = Field(default=UNSET, alias="DiskContainers")
    """Information about the disk containers."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    encrypted: Optional[bool] = Field(default=UNSET, alias="Encrypted")
    """Specifies whether the destination AMI of the imported image should be encrypted. The default KMS key for EBS is
    used unless you specify a non-default KMS key using KmsKeyId. For more information, see Amazon EBS Encryption in the
    Amazon Elastic Compute Cloud User Guide."""

    hypervisor: Optional[str] = Field(default=UNSET, alias="Hypervisor")
    """The target hypervisor platform. Valid values: xen"""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """An identifier for the symmetric KMS key to use when creating the encrypted AMI. This parameter is only required
    if you want to use a non-default KMS key; if this parameter is not specified, the default KMS key for EBS is used.
    If a KmsKeyId is specified, the Encrypted flag must also be set. The KMS key identifier may be provided in any of
    the following formats: Key ID Key alias ARN using key ID. The ID ARN contains the arn:aws:kms namespace, followed by
    the Region of the key, the Amazon Web Services account ID of the key owner, the key namespace, and then the key ID.
    For example, arn:aws:kms:u"""

    license_type: Optional[str] = Field(default=UNSET, alias="LicenseType")
    """The license type to be used for the Amazon Machine Image (AMI) after importing. Specify AWS to replace the
    source-system license with an Amazon Web Services license or BYOL to retain the source-system license. Leaving this
    parameter undefined is the same as choosing AWS when importing a Windows Server operating system, and the same as
    choosing BYOL when importing a Windows client operating system (such as Windows 10) or a Linux operating system. To
    use BYOL, you must have existing licenses with rights to use these licenses in a third party cloud, such as Amazon
    Web Services. For more informati"""

    platform: Optional[str] = Field(default=UNSET, alias="Platform")
    """The operating system of the virtual machine. If you import a VM that is compatible with Unified Extensible
    Firmware Interface (UEFI) using an EBS snapshot, you must specify a value for the platform. Valid values: Windows |
    Linux"""

    role_name: Optional[str] = Field(default=UNSET, alias="RoleName")
    """The name of the role to use when not using the default role, 'vmimport'."""

    license_specifications: Optional[list[ImportImageLicenseConfigurationRequest]] = Field(
        default=UNSET, alias="LicenseSpecifications"
    )
    """The ARNs of the license configurations."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply to the import image task during creation."""

    usage_operation: Optional[str] = Field(default=UNSET, alias="UsageOperation")
    """The usage operation value. For more information, see Licensing options in the VM Import/Export User Guide."""

    boot_mode: Optional[BootModeVariantKqcoioOrStr] = Field(default=UNSET, alias="BootMode")
    """The boot mode of the virtual machine. The uefi-preferred boot mode isn't supported for importing images. For more
    information, see Boot modes in the VM Import/Export User Guide."""


class ActionImportImageRequestDict(TypedDict):
    action: Literal["ImportImage"]
    version: Literal["2016-11-15"]
    architecture: NotRequired[str]
    client_data: NotRequired[ClientDataDict]
    client_token: NotRequired[str]
    description: NotRequired[str]
    disk_containers: NotRequired[list[ImageDiskContainerDict]]
    dry_run: NotRequired[bool]
    encrypted: NotRequired[bool]
    hypervisor: NotRequired[str]
    kms_key_id: NotRequired[str]
    license_type: NotRequired[str]
    platform: NotRequired[str]
    role_name: NotRequired[str]
    license_specifications: NotRequired[list[ImportImageLicenseConfigurationRequestDict]]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    usage_operation: NotRequired[str]
    boot_mode: NotRequired[BootModeVariantKqcoioOrStr]
