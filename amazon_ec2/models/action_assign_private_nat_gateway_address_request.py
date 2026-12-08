from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionAssignPrivateNatGatewayAddressRequest(SdkBaseModel):
    action: Literal["AssignPrivateNatGatewayAddress"] = Field(default="AssignPrivateNatGatewayAddress", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    nat_gateway_id: str = Field(alias="NatGatewayId")
    """The ID of the NAT gateway."""

    private_ip_addresses: Optional[list[str]] = Field(default=UNSET, alias="PrivateIpAddresses")
    """The private IPv4 addresses you want to assign to the private NAT gateway."""

    private_ip_address_count: Optional[int] = Field(default=UNSET, alias="PrivateIpAddressCount")
    """The number of private IP addresses to assign to the NAT gateway. You can't specify this parameter when also
    specifying private IP addresses."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionAssignPrivateNatGatewayAddressRequestDict(TypedDict):
    action: Literal["AssignPrivateNatGatewayAddress"]
    version: Literal["2016-11-15"]
    nat_gateway_id: str
    private_ip_addresses: NotRequired[list[str]]
    private_ip_address_count: NotRequired[int]
    dry_run: NotRequired[bool]
