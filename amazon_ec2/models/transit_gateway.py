from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.state_amazon_elastic_compute_cloud_transit_gateway_api import (
    StateAmazonElasticComputeCloudTransitGatewayApiOrStr,
)
from .tag_model import TagModel, TagModelDict
from .transit_gateway_options import TransitGatewayOptions, TransitGatewayOptionsDict


class TransitGateway(SdkBaseModel):
    transit_gateway_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayId")
    """The ID of the transit gateway."""

    transit_gateway_arn: Optional[str] = Field(default=UNSET, alias="TransitGatewayArn")
    """The Amazon Resource Name (ARN) of the transit gateway."""

    state: Optional[StateAmazonElasticComputeCloudTransitGatewayApiOrStr] = Field(default=UNSET, alias="State")
    """The state of the transit gateway."""

    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The ID of the Amazon Web Services account that owns the transit gateway."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the transit gateway."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The creation time."""

    options: Optional[TransitGatewayOptions] = Field(default=UNSET, alias="Options")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags for the transit gateway."""


class TransitGatewayDict(TypedDict):
    transit_gateway_id: NotRequired[str]
    transit_gateway_arn: NotRequired[str]
    state: NotRequired[StateAmazonElasticComputeCloudTransitGatewayApiOrStr]
    owner_id: NotRequired[str]
    description: NotRequired[str]
    creation_time: NotRequired[RFC3339DateTime]
    options: NotRequired[TransitGatewayOptionsDict]
    tags: NotRequired[list[TagModelDict]]
