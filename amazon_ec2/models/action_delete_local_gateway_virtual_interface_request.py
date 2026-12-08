from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeleteLocalGatewayVirtualInterfaceRequest(SdkBaseModel):
    action: Literal["DeleteLocalGatewayVirtualInterface"] = Field(
        default="DeleteLocalGatewayVirtualInterface", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    local_gateway_virtual_interface_id: str = Field(alias="LocalGatewayVirtualInterfaceId")
    """The ID of the local virtual interface to delete."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDeleteLocalGatewayVirtualInterfaceRequestDict(TypedDict):
    action: Literal["DeleteLocalGatewayVirtualInterface"]
    version: Literal["2016-11-15"]
    local_gateway_virtual_interface_id: str
    dry_run: NotRequired[bool]
