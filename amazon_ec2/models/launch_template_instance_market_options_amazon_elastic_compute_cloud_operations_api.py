from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.market_type_launch_template_instance_market_options import (
    MarketTypeLaunchTemplateInstanceMarketOptionsOrStr,
)
from .launch_template_spot_market_options import LaunchTemplateSpotMarketOptions, LaunchTemplateSpotMarketOptionsDict


class LaunchTemplateInstanceMarketOptionsAmazonElasticComputeCloudOperationsApi(SdkBaseModel):
    market_type: Optional[MarketTypeLaunchTemplateInstanceMarketOptionsOrStr] = Field(default=UNSET, alias="MarketType")
    """The market type."""

    spot_options: Optional[LaunchTemplateSpotMarketOptions] = Field(default=UNSET, alias="SpotOptions")


class LaunchTemplateInstanceMarketOptionsAmazonElasticComputeCloudOperationsApiDict(TypedDict):
    market_type: NotRequired[MarketTypeLaunchTemplateInstanceMarketOptionsOrStr]
    spot_options: NotRequired[LaunchTemplateSpotMarketOptionsDict]
