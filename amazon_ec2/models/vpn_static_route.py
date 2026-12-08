from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.source import SourceOrStr
from .enums.state_vpn_static_route import StateVpnStaticRouteOrStr


class VpnStaticRoute(SdkBaseModel):
    destination_cidr_block: Optional[str] = Field(default=UNSET, alias="DestinationCidrBlock")
    """The CIDR block associated with the local subnet of the customer data center."""

    source: Optional[SourceOrStr] = Field(default=UNSET, alias="Source")
    """Indicates how the routes were provided."""

    state: Optional[StateVpnStaticRouteOrStr] = Field(default=UNSET, alias="State")
    """The current state of the static route."""


class VpnStaticRouteDict(TypedDict):
    destination_cidr_block: NotRequired[str]
    source: NotRequired[SourceOrStr]
    state: NotRequired[StateVpnStaticRouteOrStr]
