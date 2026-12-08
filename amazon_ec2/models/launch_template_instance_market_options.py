from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.market_type_amazon_elastic_compute_cloud_instances_api import (
    MarketTypeAmazonElasticComputeCloudInstancesApiOrStr,
)
from .launch_template_spot_market_options import LaunchTemplateSpotMarketOptions, LaunchTemplateSpotMarketOptionsDict


class LaunchTemplateInstanceMarketOptions(SdkBaseModel):
    market_type: Optional[MarketTypeAmazonElasticComputeCloudInstancesApiOrStr] = Field(
        default=UNSET, alias="MarketType"
    )
    """The market type."""

    spot_options: Optional[LaunchTemplateSpotMarketOptions] = Field(default=UNSET, alias="SpotOptions")


class LaunchTemplateInstanceMarketOptionsDict(TypedDict):
    market_type: NotRequired[MarketTypeAmazonElasticComputeCloudInstancesApiOrStr]
    spot_options: NotRequired[LaunchTemplateSpotMarketOptionsDict]
