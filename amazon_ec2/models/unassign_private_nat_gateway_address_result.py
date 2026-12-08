from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .nat_gateway_address_amazon_elastic_compute_cloud_operations_api import (
    NatGatewayAddressAmazonElasticComputeCloudOperationsApi,
    NatGatewayAddressAmazonElasticComputeCloudOperationsApiDict,
)


class UnassignPrivateNatGatewayAddressResult(SdkBaseModel):
    nat_gateway_id: Optional[str] = Field(default=UNSET, alias="NatGatewayId")
    """The ID of the NAT gateway."""

    nat_gateway_addresses: Optional[list[NatGatewayAddressAmazonElasticComputeCloudOperationsApi]] = Field(
        default=UNSET, alias="NatGatewayAddresses"
    )
    """Information about the NAT gateway IP addresses."""


class UnassignPrivateNatGatewayAddressResultDict(TypedDict):
    nat_gateway_id: NotRequired[str]
    nat_gateway_addresses: NotRequired[list[NatGatewayAddressAmazonElasticComputeCloudOperationsApiDict]]
