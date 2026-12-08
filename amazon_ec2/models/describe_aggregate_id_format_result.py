from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .id_format import IdFormat, IdFormatDict


class DescribeAggregateIdFormatResult(SdkBaseModel):
    use_long_ids_aggregated: Optional[bool] = Field(default=UNSET, alias="UseLongIdsAggregated")
    """Indicates whether all resource types in the Region are configured to use longer IDs. This value is only true if
    all users are configured to use longer IDs for all resources types in the Region."""

    statuses: Optional[list[IdFormat]] = Field(default=UNSET, alias="Statuses")
    """Information about each resource's ID format."""


class DescribeAggregateIdFormatResultDict(TypedDict):
    use_long_ids_aggregated: NotRequired[bool]
    statuses: NotRequired[list[IdFormatDict]]
