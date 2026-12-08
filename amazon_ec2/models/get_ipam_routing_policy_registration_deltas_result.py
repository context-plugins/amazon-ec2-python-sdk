from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipam_routing_policy_registration_delta_amazon_elastic_compute_cloud_operations_api import (
    IpamRoutingPolicyRegistrationDeltaAmazonElasticComputeCloudOperationsApi,
    IpamRoutingPolicyRegistrationDeltaAmazonElasticComputeCloudOperationsApiDict,
)


class GetIpamRoutingPolicyRegistrationDeltasResult(SdkBaseModel):
    ipam_routing_policy_registration_deltas: Optional[
        list[IpamRoutingPolicyRegistrationDeltaAmazonElasticComputeCloudOperationsApi]
    ] = Field(default=UNSET, alias="IpamRoutingPolicyRegistrationDeltas")
    """The routing policy registration deltas."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results."""


class GetIpamRoutingPolicyRegistrationDeltasResultDict(TypedDict):
    ipam_routing_policy_registration_deltas: NotRequired[
        list[IpamRoutingPolicyRegistrationDeltaAmazonElasticComputeCloudOperationsApiDict]
    ]
    next_token: NotRequired[str]
