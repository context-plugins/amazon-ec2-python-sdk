from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.permission import PermissionOrStr


class ActionCreateNetworkInterfacePermissionRequest(SdkBaseModel):
    action: Literal["CreateNetworkInterfacePermission"] = Field(
        default="CreateNetworkInterfacePermission", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    network_interface_id: str = Field(alias="NetworkInterfaceId")
    """The ID of the network interface."""

    aws_account_id: Optional[str] = Field(default=UNSET, alias="AwsAccountId")
    """The Amazon Web Services account ID."""

    aws_service: Optional[str] = Field(default=UNSET, alias="AwsService")
    """The Amazon Web Services service. Currently not supported."""

    permission: PermissionOrStr = Field(alias="Permission")
    """The type of permission to grant."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionCreateNetworkInterfacePermissionRequestDict(TypedDict):
    action: Literal["CreateNetworkInterfacePermission"]
    version: Literal["2016-11-15"]
    network_interface_id: str
    aws_account_id: NotRequired[str]
    aws_service: NotRequired[str]
    permission: PermissionOrStr
    dry_run: NotRequired[bool]
