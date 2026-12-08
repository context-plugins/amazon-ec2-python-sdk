from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpn_connection_amazon_elastic_compute_cloud_vpn_connection_api import (
    VpnConnectionAmazonElasticComputeCloudVpnConnectionApi,
    VpnConnectionAmazonElasticComputeCloudVpnConnectionApiDict,
)


class CreateVpnConnectionResult(SdkBaseModel):
    vpn_connection: Optional[VpnConnectionAmazonElasticComputeCloudVpnConnectionApi] = Field(
        default=UNSET, alias="VpnConnection"
    )


class CreateVpnConnectionResultDict(TypedDict):
    vpn_connection: NotRequired[VpnConnectionAmazonElasticComputeCloudVpnConnectionApiDict]
