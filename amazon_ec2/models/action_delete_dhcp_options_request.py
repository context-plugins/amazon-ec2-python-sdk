from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeleteDhcpOptionsRequest(SdkBaseModel):
    action: Literal["DeleteDhcpOptions"] = Field(default="DeleteDhcpOptions", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dhcp_options_id: str = Field(alias="DhcpOptionsId")
    """The ID of the DHCP options set."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDeleteDhcpOptionsRequestDict(TypedDict):
    action: Literal["DeleteDhcpOptions"]
    version: Literal["2016-11-15"]
    dhcp_options_id: str
    dry_run: NotRequired[bool]
