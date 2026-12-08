from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeleteVpnConcentratorRequest(SdkBaseModel):
    action: Literal["DeleteVpnConcentrator"] = Field(default="DeleteVpnConcentrator", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    vpn_concentrator_id: str = Field(alias="VpnConcentratorId")
    """The ID of the VPN concentrator to delete."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDeleteVpnConcentratorRequestDict(TypedDict):
    action: Literal["DeleteVpnConcentrator"]
    version: Literal["2016-11-15"]
    vpn_concentrator_id: str
    dry_run: NotRequired[bool]
