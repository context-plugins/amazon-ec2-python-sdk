from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionAssociateClientVpnTargetNetworkRequest(SdkBaseModel):
    action: Literal["AssociateClientVpnTargetNetwork"] = Field(
        default="AssociateClientVpnTargetNetwork", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    client_vpn_endpoint_id: str = Field(alias="ClientVpnEndpointId")
    """The ID of the Client VPN endpoint."""

    subnet_id: Optional[str] = Field(default=UNSET, alias="SubnetId")
    """The ID of the subnet to associate with the Client VPN endpoint. Required for VPC-based endpoints. For Transit
    Gateway-based endpoints, use AvailabilityZone or AvailabilityZoneId instead."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see Ensuring idempotency."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone name for the Transit Gateway association. Required if when associating an Availability Zone
    with a Client VPN endpoint that uses a Transit Gateway. You cannot specify both SubnetId and AvailabilityZone."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The Availability Zone ID for the Transit Gateway association. Required if when associating an Availability Zone
    with a Client VPN endpoint that uses a Transit Gateway. You cannot specify both AvailabilityZone and
    AvailabilityZoneId."""


class ActionAssociateClientVpnTargetNetworkRequestDict(TypedDict):
    action: Literal["AssociateClientVpnTargetNetwork"]
    version: Literal["2016-11-15"]
    client_vpn_endpoint_id: str
    subnet_id: NotRequired[str]
    client_token: NotRequired[str]
    dry_run: NotRequired[bool]
    availability_zone: NotRequired[str]
    availability_zone_id: NotRequired[str]
