from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeregisterTransitGatewayMulticastGroupSourcesRequest(SdkBaseModel):
    action: Literal["DeregisterTransitGatewayMulticastGroupSources"] = Field(
        default="DeregisterTransitGatewayMulticastGroupSources", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    transit_gateway_multicast_domain_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayMulticastDomainId")
    """The ID of the transit gateway multicast domain."""

    group_ip_address: Optional[str] = Field(default=UNSET, alias="GroupIpAddress")
    """The IP address assigned to the transit gateway multicast group."""

    network_interface_ids: Optional[list[str]] = Field(default=UNSET, alias="NetworkInterfaceIds")
    """The IDs of the group sources' network interfaces."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDeregisterTransitGatewayMulticastGroupSourcesRequestDict(TypedDict):
    action: Literal["DeregisterTransitGatewayMulticastGroupSources"]
    version: Literal["2016-11-15"]
    transit_gateway_multicast_domain_id: NotRequired[str]
    group_ip_address: NotRequired[str]
    network_interface_ids: NotRequired[list[str]]
    dry_run: NotRequired[bool]
