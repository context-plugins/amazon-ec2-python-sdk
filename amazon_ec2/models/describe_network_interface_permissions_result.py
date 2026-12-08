from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_interface_permission import NetworkInterfacePermission, NetworkInterfacePermissionDict


class DescribeNetworkInterfacePermissionsResult(SdkBaseModel):
    network_interface_permissions: Optional[list[NetworkInterfacePermission]] = Field(
        default=UNSET, alias="NetworkInterfacePermissions"
    )
    """The network interface permissions."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""


class DescribeNetworkInterfacePermissionsResultDict(TypedDict):
    network_interface_permissions: NotRequired[list[NetworkInterfacePermissionDict]]
    next_token: NotRequired[str]
