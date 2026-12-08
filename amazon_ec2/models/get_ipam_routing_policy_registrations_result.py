from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipam_routing_policy_registration import IpamRoutingPolicyRegistration, IpamRoutingPolicyRegistrationDict


class GetIpamRoutingPolicyRegistrationsResult(SdkBaseModel):
    ipam_routing_policy_registrations: Optional[list[IpamRoutingPolicyRegistration]] = Field(
        default=UNSET, alias="IpamRoutingPolicyRegistrations"
    )
    """The routing policy registrations."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results."""


class GetIpamRoutingPolicyRegistrationsResultDict(TypedDict):
    ipam_routing_policy_registrations: NotRequired[list[IpamRoutingPolicyRegistrationDict]]
    next_token: NotRequired[str]
