from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpn_connection_amazon_elastic_compute_cloud_vpn_connection_api import (
    VpnConnectionAmazonElasticComputeCloudVpnConnectionApi,
    VpnConnectionAmazonElasticComputeCloudVpnConnectionApiDict,
)


class DescribeVpnConnectionsResult(SdkBaseModel):
    vpn_connections: Optional[list[VpnConnectionAmazonElasticComputeCloudVpnConnectionApi]] = Field(
        default=UNSET, alias="VpnConnections"
    )
    """Information about one or more VPN connections."""


class DescribeVpnConnectionsResultDict(TypedDict):
    vpn_connections: NotRequired[list[VpnConnectionAmazonElasticComputeCloudVpnConnectionApiDict]]
