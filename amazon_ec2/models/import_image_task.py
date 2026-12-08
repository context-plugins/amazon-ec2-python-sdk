from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.boot_mode_amazon_elastic_compute_cloud_operations_api import (
    BootModeAmazonElasticComputeCloudOperationsApiOrStr,
)
from .import_image_license_configuration_response import (
    ImportImageLicenseConfigurationResponse,
    ImportImageLicenseConfigurationResponseDict,
)
from .snapshot_detail import SnapshotDetail, SnapshotDetailDict
from .tag_model import TagModel, TagModelDict


class ImportImageTask(SdkBaseModel):
    architecture: Optional[str] = Field(default=UNSET, alias="Architecture")
    """The architecture of the virtual machine. Valid values: i386 | x86_64 | arm64"""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the import task."""

    encrypted: Optional[bool] = Field(default=UNSET, alias="Encrypted")
    """Indicates whether the image is encrypted."""

    hypervisor: Optional[str] = Field(default=UNSET, alias="Hypervisor")
    """The target hypervisor for the import task. Valid values: xen"""

    image_id: Optional[str] = Field(default=UNSET, alias="ImageId")
    """The ID of the Amazon Machine Image (AMI) of the imported virtual machine."""

    import_task_id: Optional[str] = Field(default=UNSET, alias="ImportTaskId")
    """The ID of the import image task."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """The identifier for the KMS key that was used to create the encrypted image."""

    license_type: Optional[str] = Field(default=UNSET, alias="LicenseType")
    """The license type of the virtual machine."""

    platform: Optional[str] = Field(default=UNSET, alias="Platform")
    """The description string for the import image task."""

    progress: Optional[str] = Field(default=UNSET, alias="Progress")
    """The percentage of progress of the import image task."""

    snapshot_details: Optional[list[SnapshotDetail]] = Field(default=UNSET, alias="SnapshotDetails")
    """Information about the snapshots."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """A brief status for the import image task."""

    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """A descriptive status message for the import image task."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags for the import image task."""

    license_specifications: Optional[list[ImportImageLicenseConfigurationResponse]] = Field(
        default=UNSET, alias="LicenseSpecifications"
    )
    """The ARNs of the license configurations that are associated with the import image task."""

    usage_operation: Optional[str] = Field(default=UNSET, alias="UsageOperation")
    """The usage operation value."""

    boot_mode: Optional[BootModeAmazonElasticComputeCloudOperationsApiOrStr] = Field(default=UNSET, alias="BootMode")
    """The boot mode of the virtual machine."""


class ImportImageTaskDict(TypedDict):
    architecture: NotRequired[str]
    description: NotRequired[str]
    encrypted: NotRequired[bool]
    hypervisor: NotRequired[str]
    image_id: NotRequired[str]
    import_task_id: NotRequired[str]
    kms_key_id: NotRequired[str]
    license_type: NotRequired[str]
    platform: NotRequired[str]
    progress: NotRequired[str]
    snapshot_details: NotRequired[list[SnapshotDetailDict]]
    status: NotRequired[str]
    status_message: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    license_specifications: NotRequired[list[ImportImageLicenseConfigurationResponseDict]]
    usage_operation: NotRequired[str]
    boot_mode: NotRequired[BootModeAmazonElasticComputeCloudOperationsApiOrStr]
