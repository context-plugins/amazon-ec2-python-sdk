from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.replacement_strategy_fleet_spot_capacity_rebalance import ReplacementStrategyFleetSpotCapacityRebalanceOrStr


class FleetSpotCapacityRebalance(SdkBaseModel):
    replacement_strategy: Optional[ReplacementStrategyFleetSpotCapacityRebalanceOrStr] = Field(
        default=UNSET, alias="ReplacementStrategy"
    )
    """The replacement strategy to use. Only available for fleets of type maintain. launch - EC2 Fleet launches a new
    replacement Spot Instance when a rebalance notification is emitted for an existing Spot Instance in the fleet. EC2
    Fleet does not terminate the instances that receive a rebalance notification. You can terminate the old instances,
    or you can leave them running. You are charged for all instances while they are running. launch-before-terminate -
    EC2 Fleet launches a new replacement Spot Instance when a rebalance notification is emitted for an existing Spot
    Instance in the fleet, and then"""

    termination_delay: Optional[int] = Field(default=UNSET, alias="TerminationDelay")
    """The amount of time (in seconds) that Amazon EC2 waits before terminating the old Spot Instance after launching a
    new replacement Spot Instance. Required when ReplacementStrategy is set to launch-before-terminate. Not valid when
    ReplacementStrategy is set to launch. Valid values: Minimum value of 120 seconds. Maximum value of 7200 seconds."""


class FleetSpotCapacityRebalanceDict(TypedDict):
    replacement_strategy: NotRequired[ReplacementStrategyFleetSpotCapacityRebalanceOrStr]
    termination_delay: NotRequired[int]
