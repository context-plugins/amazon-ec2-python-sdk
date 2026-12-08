from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_multicast_group import TransitGatewayMulticastGroup, TransitGatewayMulticastGroupDict


class SearchTransitGatewayMulticastGroupsResult(SdkBaseModel):
    multicast_groups: Optional[list[TransitGatewayMulticastGroup]] = Field(default=UNSET, alias="MulticastGroups")
    """Information about the transit gateway multicast group."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class SearchTransitGatewayMulticastGroupsResultDict(TypedDict):
    multicast_groups: NotRequired[list[TransitGatewayMulticastGroupDict]]
    next_token: NotRequired[str]
