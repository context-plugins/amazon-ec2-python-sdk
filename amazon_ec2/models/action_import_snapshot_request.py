from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .client_data import ClientData, ClientDataDict
from .snapshot_disk_container import SnapshotDiskContainer, SnapshotDiskContainerDict
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionImportSnapshotRequest(SdkBaseModel):
    action: Literal["ImportSnapshot"] = Field(default="ImportSnapshot", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    client_data: Optional[ClientData] = Field(default=UNSET, alias="ClientData")
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Token to enable idempotency for VM import requests."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description string for the import snapshot task."""

    disk_container: Optional[SnapshotDiskContainer] = Field(default=UNSET, alias="DiskContainer")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    encrypted: Optional[bool] = Field(default=UNSET, alias="Encrypted")
    """Specifies whether the destination snapshot of the imported image should be encrypted. The default KMS key for EBS
    is used unless you specify a non-default KMS key using KmsKeyId. For more information, see Amazon EBS Encryption in
    the Amazon Elastic Compute Cloud User Guide."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """An identifier for the symmetric KMS key to use when creating the encrypted snapshot. This parameter is only
    required if you want to use a non-default KMS key; if this parameter is not specified, the default KMS key for EBS
    is used. If a KmsKeyId is specified, the Encrypted flag must also be set. The KMS key identifier may be provided in
    any of the following formats: Key ID Key alias ARN using key ID. The ID ARN contains the arn:aws:kms namespace,
    followed by the Region of the key, the Amazon Web Services account ID of the key owner, the key namespace, and then
    the key ID. For example, arn:aws:"""

    role_name: Optional[str] = Field(default=UNSET, alias="RoleName")
    """The name of the role to use when not using the default role, 'vmimport'."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply to the import snapshot task during creation."""


class ActionImportSnapshotRequestDict(TypedDict):
    action: Literal["ImportSnapshot"]
    version: Literal["2016-11-15"]
    client_data: NotRequired[ClientDataDict]
    client_token: NotRequired[str]
    description: NotRequired[str]
    disk_container: NotRequired[SnapshotDiskContainerDict]
    dry_run: NotRequired[bool]
    encrypted: NotRequired[bool]
    kms_key_id: NotRequired[str]
    role_name: NotRequired[str]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
