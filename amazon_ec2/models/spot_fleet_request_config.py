from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.activity_status_amazon_elastic_compute_cloud_spot_fleet_request_api import (
    ActivityStatusAmazonElasticComputeCloudSpotFleetRequestApiOrStr,
)
from .enums.spot_fleet_request_state import SpotFleetRequestStateOrStr
from .spot_fleet_request_config_data_amazon_elastic_compute_cloud_spot_fleet_request_api import (
    SpotFleetRequestConfigDataAmazonElasticComputeCloudSpotFleetRequestApi,
    SpotFleetRequestConfigDataAmazonElasticComputeCloudSpotFleetRequestApiDict,
)
from .tag_model import TagModel, TagModelDict


class SpotFleetRequestConfig(SdkBaseModel):
    activity_status: Optional[ActivityStatusAmazonElasticComputeCloudSpotFleetRequestApiOrStr] = Field(
        default=UNSET, alias="ActivityStatus"
    )
    """The progress of the Spot Fleet request. If there is an error, the status is error. After all requests are placed,
    the status is pending_fulfillment. If the size of the fleet is equal to or greater than its target capacity, the
    status is fulfilled. If the size of the fleet is decreased, the status is pending_termination while Spot Instances
    are terminating."""

    create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateTime")
    """The creation date and time of the request."""

    spot_fleet_request_config: Optional[SpotFleetRequestConfigDataAmazonElasticComputeCloudSpotFleetRequestApi] = Field(
        default=UNSET, alias="SpotFleetRequestConfig"
    )
    spot_fleet_request_id: Optional[str] = Field(default=UNSET, alias="SpotFleetRequestId")
    """The ID of the Spot Fleet request."""

    spot_fleet_request_state: Optional[SpotFleetRequestStateOrStr] = Field(default=UNSET, alias="SpotFleetRequestState")
    """The state of the Spot Fleet request."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags for a Spot Fleet resource."""


class SpotFleetRequestConfigDict(TypedDict):
    activity_status: NotRequired[ActivityStatusAmazonElasticComputeCloudSpotFleetRequestApiOrStr]
    create_time: NotRequired[RFC3339DateTime]
    spot_fleet_request_config: NotRequired[SpotFleetRequestConfigDataAmazonElasticComputeCloudSpotFleetRequestApiDict]
    spot_fleet_request_id: NotRequired[str]
    spot_fleet_request_state: NotRequired[SpotFleetRequestStateOrStr]
    tags: NotRequired[list[TagModelDict]]
