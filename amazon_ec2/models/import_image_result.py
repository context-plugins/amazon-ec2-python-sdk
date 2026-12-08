from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .import_image_license_configuration_response import (
    ImportImageLicenseConfigurationResponse,
    ImportImageLicenseConfigurationResponseDict,
)
from .snapshot_detail import SnapshotDetail, SnapshotDetailDict
from .tag_model import TagModel, TagModelDict


class ImportImageResult(SdkBaseModel):
    architecture: Optional[str] = Field(default=UNSET, alias="Architecture")
    """The architecture of the virtual machine."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the import task."""

    encrypted: Optional[bool] = Field(default=UNSET, alias="Encrypted")
    """Indicates whether the AMI is encrypted."""

    hypervisor: Optional[str] = Field(default=UNSET, alias="Hypervisor")
    """The target hypervisor of the import task."""

    image_id: Optional[str] = Field(default=UNSET, alias="ImageId")
    """The ID of the Amazon Machine Image (AMI) created by the import task."""

    import_task_id: Optional[str] = Field(default=UNSET, alias="ImportTaskId")
    """The task ID of the import image task."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """The identifier for the symmetric KMS key that was used to create the encrypted AMI."""

    license_type: Optional[str] = Field(default=UNSET, alias="LicenseType")
    """The license type of the virtual machine."""

    platform: Optional[str] = Field(default=UNSET, alias="Platform")
    """The operating system of the virtual machine."""

    progress: Optional[str] = Field(default=UNSET, alias="Progress")
    """The progress of the task."""

    snapshot_details: Optional[list[SnapshotDetail]] = Field(default=UNSET, alias="SnapshotDetails")
    """Information about the snapshots."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """A brief status of the task."""

    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """A detailed status message of the import task."""

    license_specifications: Optional[list[ImportImageLicenseConfigurationResponse]] = Field(
        default=UNSET, alias="LicenseSpecifications"
    )
    """The ARNs of the license configurations."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Any tags assigned to the import image task."""

    usage_operation: Optional[str] = Field(default=UNSET, alias="UsageOperation")
    """The usage operation value."""


class ImportImageResultDict(TypedDict):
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
    license_specifications: NotRequired[list[ImportImageLicenseConfigurationResponseDict]]
    tags: NotRequired[list[TagModelDict]]
    usage_operation: NotRequired[str]
