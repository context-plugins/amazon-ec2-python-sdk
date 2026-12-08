from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_amazon_elastic_compute_cloud_route_server_peer_api import (
    StatusAmazonElasticComputeCloudRouteServerPeerApiOrStr,
)


class RouteServerBgpStatus(SdkBaseModel):
    status: Optional[StatusAmazonElasticComputeCloudRouteServerPeerApiOrStr] = Field(default=UNSET, alias="Status")
    """The operational status of the BGP session. The status enables you to monitor session liveness if you lack
    monitoring on your router/appliance."""


class RouteServerBgpStatusDict(TypedDict):
    status: NotRequired[StatusAmazonElasticComputeCloudRouteServerPeerApiOrStr]
