from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_interface_permission import NetworkInterfacePermission, NetworkInterfacePermissionDict


class CreateNetworkInterfacePermissionResult(SdkBaseModel):
    interface_permission: Optional[NetworkInterfacePermission] = Field(default=UNSET, alias="InterfacePermission")


class CreateNetworkInterfacePermissionResultDict(TypedDict):
    interface_permission: NotRequired[NetworkInterfacePermissionDict]
