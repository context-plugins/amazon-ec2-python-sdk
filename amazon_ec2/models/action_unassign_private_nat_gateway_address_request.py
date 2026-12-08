from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionUnassignPrivateNatGatewayAddressRequest(SdkBaseModel):
    action: Literal["UnassignPrivateNatGatewayAddress"] = Field(
        default="UnassignPrivateNatGatewayAddress", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    nat_gateway_id: str = Field(alias="NatGatewayId")
    """The ID of the NAT gateway."""

    private_ip_addresses: list[str] = Field(alias="PrivateIpAddresses")
    """The private IPv4 addresses you want to unassign."""

    max_drain_duration_seconds: Optional[int] = Field(default=UNSET, alias="MaxDrainDurationSeconds")
    """The maximum amount of time to wait (in seconds) before forcibly releasing the IP addresses if connections are
    still in progress. Default value is 350 seconds."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionUnassignPrivateNatGatewayAddressRequestDict(TypedDict):
    action: Literal["UnassignPrivateNatGatewayAddress"]
    version: Literal["2016-11-15"]
    nat_gateway_id: str
    private_ip_addresses: list[str]
    max_drain_duration_seconds: NotRequired[int]
    dry_run: NotRequired[bool]
