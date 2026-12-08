from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_amazon_elastic_compute_cloud_spot_datafeed_subscription_api import (
    StateAmazonElasticComputeCloudSpotDatafeedSubscriptionApiOrStr,
)
from .spot_instance_state_fault import SpotInstanceStateFault, SpotInstanceStateFaultDict


class SpotDatafeedSubscription(SdkBaseModel):
    bucket: Optional[str] = Field(default=UNSET, alias="Bucket")
    """The name of the Amazon S3 bucket where the Spot Instance data feed is located."""

    fault: Optional[SpotInstanceStateFault] = Field(default=UNSET, alias="Fault")
    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The Amazon Web Services account ID of the account."""

    prefix: Optional[str] = Field(default=UNSET, alias="Prefix")
    """The prefix for the data feed files."""

    state: Optional[StateAmazonElasticComputeCloudSpotDatafeedSubscriptionApiOrStr] = Field(
        default=UNSET, alias="State"
    )
    """The state of the Spot Instance data feed subscription."""


class SpotDatafeedSubscriptionDict(TypedDict):
    bucket: NotRequired[str]
    fault: NotRequired[SpotInstanceStateFaultDict]
    owner_id: NotRequired[str]
    prefix: NotRequired[str]
    state: NotRequired[StateAmazonElasticComputeCloudSpotDatafeedSubscriptionApiOrStr]
