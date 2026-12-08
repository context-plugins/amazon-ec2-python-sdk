from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipam_routing_policy_registration_delta import (
    IpamRoutingPolicyRegistrationDelta,
    IpamRoutingPolicyRegistrationDeltaDict,
)


class BatchModifyIpamRoutingPolicyRegistrationsResult(SdkBaseModel):
    ipam_routing_policy_registration_delta: Optional[IpamRoutingPolicyRegistrationDelta] = Field(
        default=UNSET, alias="IpamRoutingPolicyRegistrationDelta"
    )


class BatchModifyIpamRoutingPolicyRegistrationsResultDict(TypedDict):
    ipam_routing_policy_registration_delta: NotRequired[IpamRoutingPolicyRegistrationDeltaDict]
