from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.market_type_amazon_elastic_compute_cloud_instances_api import (
    MarketTypeAmazonElasticComputeCloudInstancesApiOrStr,
)
from .spot_market_options import SpotMarketOptions, SpotMarketOptionsDict


class InstanceMarketOptionsRequest(SdkBaseModel):
    market_type: Optional[MarketTypeAmazonElasticComputeCloudInstancesApiOrStr] = Field(
        default=UNSET, alias="MarketType"
    )
    """The market type."""

    spot_options: Optional[SpotMarketOptions] = Field(default=UNSET, alias="SpotOptions")


class InstanceMarketOptionsRequestDict(TypedDict):
    market_type: NotRequired[MarketTypeAmazonElasticComputeCloudInstancesApiOrStr]
    spot_options: NotRequired[SpotMarketOptionsDict]
