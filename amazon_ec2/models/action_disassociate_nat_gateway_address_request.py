from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDisassociateNatGatewayAddressRequest(SdkBaseModel):
    action: Literal["DisassociateNatGatewayAddress"] = Field(default="DisassociateNatGatewayAddress", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    nat_gateway_id: str = Field(alias="NatGatewayId")
    """The ID of the NAT gateway."""

    association_ids: list[str] = Field(alias="AssociationIds")
    """The association IDs of EIPs that have been associated with the NAT gateway."""

    max_drain_duration_seconds: Optional[int] = Field(default=UNSET, alias="MaxDrainDurationSeconds")
    """The maximum amount of time to wait (in seconds) before forcibly releasing the IP addresses if connections are
    still in progress. Default value is 350 seconds."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDisassociateNatGatewayAddressRequestDict(TypedDict):
    action: Literal["DisassociateNatGatewayAddress"]
    version: Literal["2016-11-15"]
    nat_gateway_id: str
    association_ids: list[str]
    max_drain_duration_seconds: NotRequired[int]
    dry_run: NotRequired[bool]
