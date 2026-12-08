from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .create_volume_permission import CreateVolumePermission, CreateVolumePermissionDict
from .product_code import ProductCode, ProductCodeDict


class DescribeSnapshotAttributeResult(SdkBaseModel):
    product_codes: Optional[list[ProductCode]] = Field(default=UNSET, alias="ProductCodes")
    """The product codes."""

    snapshot_id: Optional[str] = Field(default=UNSET, alias="SnapshotId")
    """The ID of the EBS snapshot."""

    create_volume_permissions: Optional[list[CreateVolumePermission]] = Field(
        default=UNSET, alias="CreateVolumePermissions"
    )
    """The users and groups that have the permissions for creating volumes from the snapshot."""


class DescribeSnapshotAttributeResultDict(TypedDict):
    product_codes: NotRequired[list[ProductCodeDict]]
    snapshot_id: NotRequired[str]
    create_volume_permissions: NotRequired[list[CreateVolumePermissionDict]]
