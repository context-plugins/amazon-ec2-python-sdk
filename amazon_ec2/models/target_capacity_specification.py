from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.default_target_capacity_type import DefaultTargetCapacityTypeOrStr
from .enums.target_capacity_unit_type_target_capacity_specification import (
    TargetCapacityUnitTypeTargetCapacitySpecificationOrStr,
)


class TargetCapacitySpecification(SdkBaseModel):
    total_target_capacity: Optional[int] = Field(default=UNSET, alias="TotalTargetCapacity")
    """The number of units to request, filled the default target capacity type."""

    on_demand_target_capacity: Optional[int] = Field(default=UNSET, alias="OnDemandTargetCapacity")
    """The number of On-Demand units to request. If you specify a target capacity for Spot units, you cannot specify a
    target capacity for On-Demand units."""

    spot_target_capacity: Optional[int] = Field(default=UNSET, alias="SpotTargetCapacity")
    """The maximum number of Spot units to launch. If you specify a target capacity for On-Demand units, you cannot
    specify a target capacity for Spot units."""

    default_target_capacity_type: Optional[DefaultTargetCapacityTypeOrStr] = Field(
        default=UNSET, alias="DefaultTargetCapacityType"
    )
    """The default target capacity type."""

    target_capacity_unit_type: Optional[TargetCapacityUnitTypeTargetCapacitySpecificationOrStr] = Field(
        default=UNSET, alias="TargetCapacityUnitType"
    )
    """The unit for the target capacity."""


class TargetCapacitySpecificationDict(TypedDict):
    total_target_capacity: NotRequired[int]
    on_demand_target_capacity: NotRequired[int]
    spot_target_capacity: NotRequired[int]
    default_target_capacity_type: NotRequired[DefaultTargetCapacityTypeOrStr]
    target_capacity_unit_type: NotRequired[TargetCapacityUnitTypeTargetCapacitySpecificationOrStr]
