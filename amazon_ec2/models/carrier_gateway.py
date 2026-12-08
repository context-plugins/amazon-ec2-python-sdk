from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_amazon_elastic_compute_cloud_carrier_gateway_api import (
    StateAmazonElasticComputeCloudCarrierGatewayApiOrStr,
)
from .tag_model import TagModel, TagModelDict


class CarrierGateway(SdkBaseModel):
    carrier_gateway_id: Optional[str] = Field(default=UNSET, alias="CarrierGatewayId")
    """The ID of the carrier gateway."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The ID of the VPC associated with the carrier gateway."""

    state: Optional[StateAmazonElasticComputeCloudCarrierGatewayApiOrStr] = Field(default=UNSET, alias="State")
    """The state of the carrier gateway."""

    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The Amazon Web Services account ID of the owner of the carrier gateway."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags assigned to the carrier gateway."""


class CarrierGatewayDict(TypedDict):
    carrier_gateway_id: NotRequired[str]
    vpc_id: NotRequired[str]
    state: NotRequired[StateAmazonElasticComputeCloudCarrierGatewayApiOrStr]
    owner_id: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
