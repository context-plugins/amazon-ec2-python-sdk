from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_amazon_elastic_compute_cloud_route_server_propagation_api import (
    StateAmazonElasticComputeCloudRouteServerPropagationApiOrStr,
)


class RouteServerPropagation(SdkBaseModel):
    route_server_id: Optional[str] = Field(default=UNSET, alias="RouteServerId")
    """The ID of the route server configured for route propagation."""

    route_table_id: Optional[str] = Field(default=UNSET, alias="RouteTableId")
    """The ID of the route table configured for route server propagation."""

    state: Optional[StateAmazonElasticComputeCloudRouteServerPropagationApiOrStr] = Field(default=UNSET, alias="State")
    """The current state of route propagation."""


class RouteServerPropagationDict(TypedDict):
    route_server_id: NotRequired[str]
    route_table_id: NotRequired[str]
    state: NotRequired[StateAmazonElasticComputeCloudRouteServerPropagationApiOrStr]
