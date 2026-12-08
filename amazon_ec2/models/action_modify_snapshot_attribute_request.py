from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .create_volume_permission_modifications import (
    CreateVolumePermissionModifications,
    CreateVolumePermissionModificationsDict,
)
from .enums.attribute_variant_vfyixn import AttributeVariantVfyixnOrStr
from .enums.operation_type_amazon_elastic_compute_cloud_snapshot_attribute_api import (
    OperationTypeAmazonElasticComputeCloudSnapshotAttributeApiOrStr,
)


class ActionModifySnapshotAttributeRequest(SdkBaseModel):
    action: Literal["ModifySnapshotAttribute"] = Field(default="ModifySnapshotAttribute", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    attribute: Optional[AttributeVariantVfyixnOrStr] = Field(default=UNSET, alias="Attribute")
    """The snapshot attribute to modify. Only volume creation permissions can be modified."""

    create_volume_permission: Optional[CreateVolumePermissionModifications] = Field(
        default=UNSET, alias="CreateVolumePermission"
    )
    group_names: Optional[list[str]] = Field(default=UNSET, alias="GroupNames")
    """The group to modify for the snapshot."""

    operation_type: Optional[OperationTypeAmazonElasticComputeCloudSnapshotAttributeApiOrStr] = Field(
        default=UNSET, alias="OperationType"
    )
    """The type of operation to perform to the attribute."""

    snapshot_id: str = Field(alias="SnapshotId")
    """The ID of the snapshot."""

    user_ids: Optional[list[str]] = Field(default=UNSET, alias="UserIds")
    """The account ID to modify for the snapshot."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionModifySnapshotAttributeRequestDict(TypedDict):
    action: Literal["ModifySnapshotAttribute"]
    version: Literal["2016-11-15"]
    attribute: NotRequired[AttributeVariantVfyixnOrStr]
    create_volume_permission: NotRequired[CreateVolumePermissionModificationsDict]
    group_names: NotRequired[list[str]]
    operation_type: NotRequired[OperationTypeAmazonElasticComputeCloudSnapshotAttributeApiOrStr]
    snapshot_id: str
    user_ids: NotRequired[list[str]]
    dry_run: NotRequired[bool]
