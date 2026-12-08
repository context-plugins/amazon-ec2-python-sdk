from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_route_amazon_elastic_compute_cloud_transit_gateway_route_api import (
    TransitGatewayRouteAmazonElasticComputeCloudTransitGatewayRouteApi,
    TransitGatewayRouteAmazonElasticComputeCloudTransitGatewayRouteApiDict,
)


class SearchTransitGatewayRoutesResult(SdkBaseModel):
    routes: Optional[list[TransitGatewayRouteAmazonElasticComputeCloudTransitGatewayRouteApi]] = Field(
        default=UNSET, alias="Routes"
    )
    """Information about the routes."""

    additional_routes_available: Optional[bool] = Field(default=UNSET, alias="AdditionalRoutesAvailable")
    """Indicates whether there are additional routes available."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class SearchTransitGatewayRoutesResultDict(TypedDict):
    routes: NotRequired[list[TransitGatewayRouteAmazonElasticComputeCloudTransitGatewayRouteApiDict]]
    additional_routes_available: NotRequired[bool]
    next_token: NotRequired[str]
