from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionApplySecurityGroupsToClientVpnTargetNetworkRequest(SdkBaseModel):
    action: Literal["ApplySecurityGroupsToClientVpnTargetNetwork"] = Field(
        default="ApplySecurityGroupsToClientVpnTargetNetwork", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    client_vpn_endpoint_id: str = Field(alias="ClientVpnEndpointId")
    """The ID of the Client VPN endpoint."""

    vpc_id: str = Field(alias="VpcId")
    """The ID of the VPC in which the associated target network is located."""

    security_group_ids: list[str] = Field(alias="SecurityGroupIds")
    """The IDs of the security groups to apply to the associated target network. Up to 5 security groups can be applied
    to an associated target network."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionApplySecurityGroupsToClientVpnTargetNetworkRequestDict(TypedDict):
    action: Literal["ApplySecurityGroupsToClientVpnTargetNetwork"]
    version: Literal["2016-11-15"]
    client_vpn_endpoint_id: str
    vpc_id: str
    security_group_ids: list[str]
    dry_run: NotRequired[bool]
