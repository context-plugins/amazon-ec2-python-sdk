from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_metering_policy import TransitGatewayMeteringPolicy, TransitGatewayMeteringPolicyDict


class DescribeTransitGatewayMeteringPoliciesResult(SdkBaseModel):
    transit_gateway_metering_policies: Optional[list[TransitGatewayMeteringPolicy]] = Field(
        default=UNSET, alias="TransitGatewayMeteringPolicies"
    )
    """Information about the transit gateway metering policies."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeTransitGatewayMeteringPoliciesResultDict(TypedDict):
    transit_gateway_metering_policies: NotRequired[list[TransitGatewayMeteringPolicyDict]]
    next_token: NotRequired[str]
