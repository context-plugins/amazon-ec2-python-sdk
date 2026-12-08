from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .target_network import TargetNetwork, TargetNetworkDict


class DescribeClientVpnTargetNetworksResult(SdkBaseModel):
    client_vpn_target_networks: Optional[list[TargetNetwork]] = Field(default=UNSET, alias="ClientVpnTargetNetworks")
    """Information about the associated target networks."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeClientVpnTargetNetworksResultDict(TypedDict):
    client_vpn_target_networks: NotRequired[list[TargetNetworkDict]]
    next_token: NotRequired[str]
