from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.default_target_capacity_type import DefaultTargetCapacityTypeOrStr
from .enums.target_capacity_unit_type import TargetCapacityUnitTypeOrStr


class TargetCapacitySpecificationRequest(SdkBaseModel):
    total_target_capacity: int = Field(alias="TotalTargetCapacity")
    """The number of units to request, filled using the default target capacity type."""

    on_demand_target_capacity: Optional[int] = Field(default=UNSET, alias="OnDemandTargetCapacity")
    """The number of On-Demand units to request."""

    spot_target_capacity: Optional[int] = Field(default=UNSET, alias="SpotTargetCapacity")
    """The number of Spot units to request."""

    default_target_capacity_type: Optional[DefaultTargetCapacityTypeOrStr] = Field(
        default=UNSET, alias="DefaultTargetCapacityType"
    )
    """The default target capacity type."""

    target_capacity_unit_type: Optional[TargetCapacityUnitTypeOrStr] = Field(
        default=UNSET, alias="TargetCapacityUnitType"
    )
    """The unit for the target capacity. You can specify this parameter only when using attributed-based instance type
    selection. Default: units (the number of instances)"""


class TargetCapacitySpecificationRequestDict(TypedDict):
    total_target_capacity: int
    on_demand_target_capacity: NotRequired[int]
    spot_target_capacity: NotRequired[int]
    default_target_capacity_type: NotRequired[DefaultTargetCapacityTypeOrStr]
    target_capacity_unit_type: NotRequired[TargetCapacityUnitTypeOrStr]
