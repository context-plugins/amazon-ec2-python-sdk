from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteVpnConcentratorRequest(SdkBaseModel):
    vpn_concentrator_id: str = Field(alias="VpnConcentratorId")
    """The ID of the VPN concentrator to delete."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class DeleteVpnConcentratorRequestDict(TypedDict):
    vpn_concentrator_id: str
    dry_run: NotRequired[bool]
