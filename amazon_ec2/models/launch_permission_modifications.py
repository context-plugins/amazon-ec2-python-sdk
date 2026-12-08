from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .launch_permission import LaunchPermission, LaunchPermissionDict


class LaunchPermissionModifications(SdkBaseModel):
    add: Optional[list[LaunchPermission]] = Field(default=UNSET, alias="Add")
    """The Amazon Web Services account ID, organization ARN, or OU ARN to add to the list of launch permissions for the
    AMI."""

    remove: Optional[list[LaunchPermission]] = Field(default=UNSET, alias="Remove")
    """The Amazon Web Services account ID, organization ARN, or OU ARN to remove from the list of launch permissions for
    the AMI."""


class LaunchPermissionModificationsDict(TypedDict):
    add: NotRequired[list[LaunchPermissionDict]]
    remove: NotRequired[list[LaunchPermissionDict]]
