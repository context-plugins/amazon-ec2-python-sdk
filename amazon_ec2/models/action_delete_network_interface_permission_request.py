from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeleteNetworkInterfacePermissionRequest(SdkBaseModel):
    action: Literal["DeleteNetworkInterfacePermission"] = Field(
        default="DeleteNetworkInterfacePermission", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    network_interface_permission_id: str = Field(alias="NetworkInterfacePermissionId")
    """The ID of the network interface permission."""

    force: Optional[bool] = Field(default=UNSET, alias="Force")
    """Specify true to remove the permission even if the network interface is attached to an instance."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDeleteNetworkInterfacePermissionRequestDict(TypedDict):
    action: Literal["DeleteNetworkInterfacePermission"]
    version: Literal["2016-11-15"]
    network_interface_permission_id: str
    force: NotRequired[bool]
    dry_run: NotRequired[bool]
