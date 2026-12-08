from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_amazon_elastic_compute_cloud_ipam_routing_policy_registration_api import (
    StateAmazonElasticComputeCloudIpamRoutingPolicyRegistrationApiOrStr,
)


class IpamRoutingPolicyRegistrationDelta(SdkBaseModel):
    delta_id: Optional[str] = Field(default=UNSET, alias="DeltaId")
    """The unique identifier of the delta."""

    delta_json: Optional[str] = Field(default=UNSET, alias="DeltaJson")
    """The JSON specification describing the changes applied in this delta."""

    state: Optional[StateAmazonElasticComputeCloudIpamRoutingPolicyRegistrationApiOrStr] = Field(
        default=UNSET, alias="State"
    )
    """The state of the delta. Valid values: pending | published | failed."""

    state_message: Optional[str] = Field(default=UNSET, alias="StateMessage")
    """A message describing the current state, including error information if the delta failed."""


class IpamRoutingPolicyRegistrationDeltaDict(TypedDict):
    delta_id: NotRequired[str]
    delta_json: NotRequired[str]
    state: NotRequired[StateAmazonElasticComputeCloudIpamRoutingPolicyRegistrationApiOrStr]
    state_message: NotRequired[str]
