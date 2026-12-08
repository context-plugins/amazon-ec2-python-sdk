from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_amazon_elastic_compute_cloud_transit_gateway_multicast_domain_api import (
    StateAmazonElasticComputeCloudTransitGatewayMulticastDomainApiOrStr,
)


class SubnetAssociation(SdkBaseModel):
    subnet_id: Optional[str] = Field(default=UNSET, alias="SubnetId")
    """The ID of the subnet."""

    state: Optional[StateAmazonElasticComputeCloudTransitGatewayMulticastDomainApiOrStr] = Field(
        default=UNSET, alias="State"
    )
    """The state of the subnet association."""


class SubnetAssociationDict(TypedDict):
    subnet_id: NotRequired[str]
    state: NotRequired[StateAmazonElasticComputeCloudTransitGatewayMulticastDomainApiOrStr]
