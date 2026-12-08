from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_ipam_routing_policy_registration import StateIpamRoutingPolicyRegistrationOrStr


class IpamRoutingPolicyRegistration(SdkBaseModel):
    cidr: Optional[str] = Field(default=UNSET, alias="Cidr")
    """The IP address prefix in CIDR notation authorized by the ROA."""

    asns: Optional[list[str]] = Field(default=UNSET, alias="Asns")
    """The Autonomous System Numbers (ASNs) authorized to originate the prefix."""

    permit_more_specific_announcements: Optional[bool] = Field(default=UNSET, alias="PermitMoreSpecificAnnouncements")
    """Specifies whether to permit more specific route announcements than the CIDR prefix. When enabled, ASNs can
    announce sub-prefixes of the authorized CIDR up to the specified maximum length. Default: false."""

    max_length: Optional[int] = Field(default=UNSET, alias="MaxLength")
    """The maximum prefix length that the ASNs are authorized to announce."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the routing policy registration."""

    latest_delta_id: Optional[str] = Field(default=UNSET, alias="LatestDeltaId")
    """The ID of the most recent delta that modified this registration."""

    state: Optional[StateIpamRoutingPolicyRegistrationOrStr] = Field(default=UNSET, alias="State")
    """The state of the routing policy registration. Valid values: pending-activate | activate-failed |
    create-in-progress | create-complete | update-in-progress | update-complete | delete-in-progress |
    delete-complete."""


class IpamRoutingPolicyRegistrationDict(TypedDict):
    cidr: NotRequired[str]
    asns: NotRequired[list[str]]
    permit_more_specific_announcements: NotRequired[bool]
    max_length: NotRequired[int]
    description: NotRequired[str]
    latest_delta_id: NotRequired[str]
    state: NotRequired[StateIpamRoutingPolicyRegistrationOrStr]
