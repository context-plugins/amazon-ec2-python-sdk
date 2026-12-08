from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResetNetworkInterfaceAttributeRequest(SdkBaseModel):
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    network_interface_id: str = Field(alias="NetworkInterfaceId")
    """The ID of the network interface."""

    source_dest_check: Optional[str] = Field(default=UNSET, alias="SourceDestCheck")
    """The source/destination checking attribute. Resets the value to true."""


class ResetNetworkInterfaceAttributeRequestDict(TypedDict):
    dry_run: NotRequired[bool]
    network_interface_id: str
    source_dest_check: NotRequired[str]
