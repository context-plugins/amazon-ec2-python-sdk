from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteLocalGatewayVirtualInterfaceGroupRequest(SdkBaseModel):
    local_gateway_virtual_interface_group_id: str = Field(alias="LocalGatewayVirtualInterfaceGroupId")
    """The ID of the local gateway virtual interface group to delete."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class DeleteLocalGatewayVirtualInterfaceGroupRequestDict(TypedDict):
    local_gateway_virtual_interface_group_id: str
    dry_run: NotRequired[bool]
