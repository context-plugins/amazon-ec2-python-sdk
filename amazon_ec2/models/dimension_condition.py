from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.comparison import ComparisonOrStr
from .enums.dimension import DimensionOrStr


class DimensionCondition(SdkBaseModel):
    dimension: Optional[DimensionOrStr] = Field(default=UNSET, alias="Dimension")
    """The name of the dimension to filter by."""

    comparison: Optional[ComparisonOrStr] = Field(default=UNSET, alias="Comparison")
    """The comparison operator to use for the filter."""

    values: Optional[list[str]] = Field(default=UNSET, alias="Values")
    """The list of values to match against the specified dimension. For 'equals' comparison, only the first value is
    used. For 'in' comparison, any matching value will satisfy the condition."""


class DimensionConditionDict(TypedDict):
    dimension: NotRequired[DimensionOrStr]
    comparison: NotRequired[ComparisonOrStr]
    values: NotRequired[list[str]]
