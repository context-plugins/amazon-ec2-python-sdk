from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.current_fleet_state_amazon_elastic_compute_cloud_fleet_api import (
    CurrentFleetStateAmazonElasticComputeCloudFleetApiOrStr,
)
from .enums.previous_fleet_state_amazon_elastic_compute_cloud_fleet_api import (
    PreviousFleetStateAmazonElasticComputeCloudFleetApiOrStr,
)


class DeleteFleetSuccessItem(SdkBaseModel):
    current_fleet_state: Optional[CurrentFleetStateAmazonElasticComputeCloudFleetApiOrStr] = Field(
        default=UNSET, alias="CurrentFleetState"
    )
    """The current state of the EC2 Fleet."""

    previous_fleet_state: Optional[PreviousFleetStateAmazonElasticComputeCloudFleetApiOrStr] = Field(
        default=UNSET, alias="PreviousFleetState"
    )
    """The previous state of the EC2 Fleet."""

    fleet_id: Optional[str] = Field(default=UNSET, alias="FleetId")
    """The ID of the EC2 Fleet."""


class DeleteFleetSuccessItemDict(TypedDict):
    current_fleet_state: NotRequired[CurrentFleetStateAmazonElasticComputeCloudFleetApiOrStr]
    previous_fleet_state: NotRequired[PreviousFleetStateAmazonElasticComputeCloudFleetApiOrStr]
    fleet_id: NotRequired[str]
