from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .spot_capacity_rebalance import SpotCapacityRebalance, SpotCapacityRebalanceDict


class SpotMaintenanceStrategies(SdkBaseModel):
    capacity_rebalance: Optional[SpotCapacityRebalance] = Field(default=UNSET, alias="CapacityRebalance")


class SpotMaintenanceStrategiesDict(TypedDict):
    capacity_rebalance: NotRequired[SpotCapacityRebalanceDict]
