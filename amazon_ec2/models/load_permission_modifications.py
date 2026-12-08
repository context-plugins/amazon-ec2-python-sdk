from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .load_permission_request import LoadPermissionRequest, LoadPermissionRequestDict


class LoadPermissionModifications(SdkBaseModel):
    add: Optional[list[LoadPermissionRequest]] = Field(default=UNSET, alias="Add")
    """The load permissions to add."""

    remove: Optional[list[LoadPermissionRequest]] = Field(default=UNSET, alias="Remove")
    """The load permissions to remove."""


class LoadPermissionModificationsDict(TypedDict):
    add: NotRequired[list[LoadPermissionRequestDict]]
    remove: NotRequired[list[LoadPermissionRequestDict]]
