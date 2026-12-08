from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dimension_condition import DimensionCondition, DimensionConditionDict


class CapacityManagerCondition(SdkBaseModel):
    dimension_condition: Optional[DimensionCondition] = Field(default=UNSET, alias="DimensionCondition")


class CapacityManagerConditionDict(TypedDict):
    dimension_condition: NotRequired[DimensionConditionDict]
