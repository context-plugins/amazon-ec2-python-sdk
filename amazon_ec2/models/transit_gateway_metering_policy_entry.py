from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.metered_account_transit_gateway_metering_policy_entry import (
    MeteredAccountTransitGatewayMeteringPolicyEntryOrStr,
)
from .enums.state_amazon_elastic_compute_cloud_transit_gateway_metering_policy_entry_api import (
    StateAmazonElasticComputeCloudTransitGatewayMeteringPolicyEntryApiOrStr,
)
from .transit_gateway_metering_policy_rule import TransitGatewayMeteringPolicyRule, TransitGatewayMeteringPolicyRuleDict


class TransitGatewayMeteringPolicyEntry(SdkBaseModel):
    policy_rule_number: Optional[str] = Field(default=UNSET, alias="PolicyRuleNumber")
    """The rule number of the metering policy entry."""

    metered_account: Optional[MeteredAccountTransitGatewayMeteringPolicyEntryOrStr] = Field(
        default=UNSET, alias="MeteredAccount"
    )
    """The Amazon Web Services account ID to which the metered traffic is attributed."""

    state: Optional[StateAmazonElasticComputeCloudTransitGatewayMeteringPolicyEntryApiOrStr] = Field(
        default=UNSET, alias="State"
    )
    """The state of the metering policy entry."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedAt")
    """The date and time when the metering policy entry was last updated."""

    update_effective_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdateEffectiveAt")
    """The date and time when the metering policy entry update becomes effective."""

    metering_policy_rule: Optional[TransitGatewayMeteringPolicyRule] = Field(default=UNSET, alias="MeteringPolicyRule")


class TransitGatewayMeteringPolicyEntryDict(TypedDict):
    policy_rule_number: NotRequired[str]
    metered_account: NotRequired[MeteredAccountTransitGatewayMeteringPolicyEntryOrStr]
    state: NotRequired[StateAmazonElasticComputeCloudTransitGatewayMeteringPolicyEntryApiOrStr]
    updated_at: NotRequired[RFC3339DateTime]
    update_effective_at: NotRequired[RFC3339DateTime]
    metering_policy_rule: NotRequired[TransitGatewayMeteringPolicyRuleDict]
