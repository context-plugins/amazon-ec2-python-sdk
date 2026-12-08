from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.permission_network_interface_permission import PermissionNetworkInterfacePermissionOrStr
from .network_interface_permission_state import NetworkInterfacePermissionState, NetworkInterfacePermissionStateDict


class NetworkInterfacePermission(SdkBaseModel):
    network_interface_permission_id: Optional[str] = Field(default=UNSET, alias="NetworkInterfacePermissionId")
    """The ID of the network interface permission."""

    network_interface_id: Optional[str] = Field(default=UNSET, alias="NetworkInterfaceId")
    """The ID of the network interface."""

    aws_account_id: Optional[str] = Field(default=UNSET, alias="AwsAccountId")
    """The Amazon Web Services account ID."""

    aws_service: Optional[str] = Field(default=UNSET, alias="AwsService")
    """The Amazon Web Services service."""

    permission: Optional[PermissionNetworkInterfacePermissionOrStr] = Field(default=UNSET, alias="Permission")
    """The type of permission."""

    permission_state: Optional[NetworkInterfacePermissionState] = Field(default=UNSET, alias="PermissionState")


class NetworkInterfacePermissionDict(TypedDict):
    network_interface_permission_id: NotRequired[str]
    network_interface_id: NotRequired[str]
    aws_account_id: NotRequired[str]
    aws_service: NotRequired[str]
    permission: NotRequired[PermissionNetworkInterfacePermissionOrStr]
    permission_state: NotRequired[NetworkInterfacePermissionStateDict]
