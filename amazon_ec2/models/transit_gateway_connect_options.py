from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.protocol_amazon_elastic_compute_cloud_transit_gateway_connect_api import (
    ProtocolAmazonElasticComputeCloudTransitGatewayConnectApiOrStr,
)


class TransitGatewayConnectOptions(SdkBaseModel):
    protocol: Optional[ProtocolAmazonElasticComputeCloudTransitGatewayConnectApiOrStr] = Field(
        default=UNSET, alias="Protocol"
    )
    """The tunnel protocol."""


class TransitGatewayConnectOptionsDict(TypedDict):
    protocol: NotRequired[ProtocolAmazonElasticComputeCloudTransitGatewayConnectApiOrStr]
