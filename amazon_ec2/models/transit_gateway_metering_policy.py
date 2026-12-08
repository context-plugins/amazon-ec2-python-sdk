from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.state_amazon_elastic_compute_cloud_transit_gateway_metering_policy_api import (
    StateAmazonElasticComputeCloudTransitGatewayMeteringPolicyApiOrStr,
)
from .tag_model import TagModel, TagModelDict


class TransitGatewayMeteringPolicy(SdkBaseModel):
    transit_gateway_metering_policy_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayMeteringPolicyId")
    """The ID of the transit gateway metering policy."""

    transit_gateway_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayId")
    """The ID of the transit gateway associated with the metering policy."""

    middlebox_attachment_ids: Optional[list[str]] = Field(default=UNSET, alias="MiddleboxAttachmentIds")
    """The IDs of the middlebox attachments associated with the metering policy."""

    state: Optional[StateAmazonElasticComputeCloudTransitGatewayMeteringPolicyApiOrStr] = Field(
        default=UNSET, alias="State"
    )
    """The state of the transit gateway metering policy."""

    update_effective_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdateEffectiveAt")
    """The date and time when the metering policy update becomes effective."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags assigned to the transit gateway metering policy."""


class TransitGatewayMeteringPolicyDict(TypedDict):
    transit_gateway_metering_policy_id: NotRequired[str]
    transit_gateway_id: NotRequired[str]
    middlebox_attachment_ids: NotRequired[list[str]]
    state: NotRequired[StateAmazonElasticComputeCloudTransitGatewayMeteringPolicyApiOrStr]
    update_effective_at: NotRequired[RFC3339DateTime]
    tags: NotRequired[list[TagModelDict]]
