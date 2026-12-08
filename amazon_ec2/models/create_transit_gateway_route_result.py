from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_route_amazon_elastic_compute_cloud_transit_gateway_route_api import (
    TransitGatewayRouteAmazonElasticComputeCloudTransitGatewayRouteApi,
    TransitGatewayRouteAmazonElasticComputeCloudTransitGatewayRouteApiDict,
)


class CreateTransitGatewayRouteResult(SdkBaseModel):
    route: Optional[TransitGatewayRouteAmazonElasticComputeCloudTransitGatewayRouteApi] = Field(
        default=UNSET, alias="Route"
    )


class CreateTransitGatewayRouteResultDict(TypedDict):
    route: NotRequired[TransitGatewayRouteAmazonElasticComputeCloudTransitGatewayRouteApiDict]
