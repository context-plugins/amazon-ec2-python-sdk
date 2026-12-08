from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .fleet_spot_capacity_rebalance import FleetSpotCapacityRebalance, FleetSpotCapacityRebalanceDict


class FleetSpotMaintenanceStrategies(SdkBaseModel):
    capacity_rebalance: Optional[FleetSpotCapacityRebalance] = Field(default=UNSET, alias="CapacityRebalance")


class FleetSpotMaintenanceStrategiesDict(TypedDict):
    capacity_rebalance: NotRequired[FleetSpotCapacityRebalanceDict]
