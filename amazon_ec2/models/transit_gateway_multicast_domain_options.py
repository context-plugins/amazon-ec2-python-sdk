from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.auto_accept_shared_associations_transit_gateway_multicast_domain_options import (
    AutoAcceptSharedAssociationsTransitGatewayMulticastDomainOptionsOrStr,
)
from .enums.igmpv2_support_transit_gateway_multicast_domain_options import (
    Igmpv2SupportTransitGatewayMulticastDomainOptionsOrStr,
)
from .enums.static_sources_support_transit_gateway_multicast_domain_options import (
    StaticSourcesSupportTransitGatewayMulticastDomainOptionsOrStr,
)


class TransitGatewayMulticastDomainOptions(SdkBaseModel):
    igmpv2_support: Optional[Igmpv2SupportTransitGatewayMulticastDomainOptionsOrStr] = Field(
        default=UNSET, alias="Igmpv2Support"
    )
    """Indicates whether Internet Group Management Protocol (IGMP) version 2 is turned on for the transit gateway
    multicast domain."""

    static_sources_support: Optional[StaticSourcesSupportTransitGatewayMulticastDomainOptionsOrStr] = Field(
        default=UNSET, alias="StaticSourcesSupport"
    )
    """Indicates whether support for statically configuring transit gateway multicast group sources is turned on."""

    auto_accept_shared_associations: Optional[
        AutoAcceptSharedAssociationsTransitGatewayMulticastDomainOptionsOrStr
    ] = Field(default=UNSET, alias="AutoAcceptSharedAssociations")
    """Indicates whether to automatically cross-account subnet associations that are associated with the transit gateway
    multicast domain."""


class TransitGatewayMulticastDomainOptionsDict(TypedDict):
    igmpv2_support: NotRequired[Igmpv2SupportTransitGatewayMulticastDomainOptionsOrStr]
    static_sources_support: NotRequired[StaticSourcesSupportTransitGatewayMulticastDomainOptionsOrStr]
    auto_accept_shared_associations: NotRequired[AutoAcceptSharedAssociationsTransitGatewayMulticastDomainOptionsOrStr]
