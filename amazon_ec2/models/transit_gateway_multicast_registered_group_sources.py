from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TransitGatewayMulticastRegisteredGroupSources(SdkBaseModel):
    transit_gateway_multicast_domain_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayMulticastDomainId")
    """The ID of the transit gateway multicast domain."""

    registered_network_interface_ids: Optional[list[str]] = Field(default=UNSET, alias="RegisteredNetworkInterfaceIds")
    """The IDs of the network interfaces members registered with the transit gateway multicast group."""

    group_ip_address: Optional[str] = Field(default=UNSET, alias="GroupIpAddress")
    """The IP address assigned to the transit gateway multicast group."""


class TransitGatewayMulticastRegisteredGroupSourcesDict(TypedDict):
    transit_gateway_multicast_domain_id: NotRequired[str]
    registered_network_interface_ids: NotRequired[list[str]]
    group_ip_address: NotRequired[str]
