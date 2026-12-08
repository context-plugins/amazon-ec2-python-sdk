from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .fleet_spot_capacity_rebalance_request import (
    FleetSpotCapacityRebalanceRequest,
    FleetSpotCapacityRebalanceRequestDict,
)


class FleetSpotMaintenanceStrategiesRequest(SdkBaseModel):
    capacity_rebalance: Optional[FleetSpotCapacityRebalanceRequest] = Field(default=UNSET, alias="CapacityRebalance")


class FleetSpotMaintenanceStrategiesRequestDict(TypedDict):
    capacity_rebalance: NotRequired[FleetSpotCapacityRebalanceRequestDict]
