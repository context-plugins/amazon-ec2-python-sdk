from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .create_volume_permission import CreateVolumePermission, CreateVolumePermissionDict


class CreateVolumePermissionModifications(SdkBaseModel):
    add: Optional[list[CreateVolumePermission]] = Field(default=UNSET, alias="Add")
    """Adds the specified Amazon Web Services account ID or group to the list."""

    remove: Optional[list[CreateVolumePermission]] = Field(default=UNSET, alias="Remove")
    """Removes the specified Amazon Web Services account ID or group from the list."""


class CreateVolumePermissionModificationsDict(TypedDict):
    add: NotRequired[list[CreateVolumePermissionDict]]
    remove: NotRequired[list[CreateVolumePermissionDict]]
