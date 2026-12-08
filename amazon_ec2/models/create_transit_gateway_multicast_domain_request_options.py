from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.auto_accept_shared_associations import AutoAcceptSharedAssociationsOrStr
from .enums.igmpv2_support import Igmpv2SupportOrStr
from .enums.static_sources_support import StaticSourcesSupportOrStr


class CreateTransitGatewayMulticastDomainRequestOptions(SdkBaseModel):
    igmpv2_support: Optional[Igmpv2SupportOrStr] = Field(default=UNSET, alias="Igmpv2Support")
    """Specify whether to enable Internet Group Management Protocol (IGMP) version 2 for the transit gateway multicast
    domain."""

    static_sources_support: Optional[StaticSourcesSupportOrStr] = Field(default=UNSET, alias="StaticSourcesSupport")
    """Specify whether to enable support for statically configuring multicast group sources for a domain."""

    auto_accept_shared_associations: Optional[AutoAcceptSharedAssociationsOrStr] = Field(
        default=UNSET, alias="AutoAcceptSharedAssociations"
    )
    """Indicates whether to automatically accept cross-account subnet associations that are associated with the transit
    gateway multicast domain."""


class CreateTransitGatewayMulticastDomainRequestOptionsDict(TypedDict):
    igmpv2_support: NotRequired[Igmpv2SupportOrStr]
    static_sources_support: NotRequired[StaticSourcesSupportOrStr]
    auto_accept_shared_associations: NotRequired[AutoAcceptSharedAssociationsOrStr]
