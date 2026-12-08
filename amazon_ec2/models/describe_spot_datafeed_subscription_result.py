from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .spot_datafeed_subscription import SpotDatafeedSubscription, SpotDatafeedSubscriptionDict


class DescribeSpotDatafeedSubscriptionResult(SdkBaseModel):
    spot_datafeed_subscription: Optional[SpotDatafeedSubscription] = Field(
        default=UNSET, alias="SpotDatafeedSubscription"
    )


class DescribeSpotDatafeedSubscriptionResultDict(TypedDict):
    spot_datafeed_subscription: NotRequired[SpotDatafeedSubscriptionDict]
