from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class MetricPoint(SdkBaseModel):
    start_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartDate")
    """The start date for the metric point. The starting date for the metric point. The starting time must be formatted
    as yyyy-mm-ddThh:mm:ss. For example, 2022-06-10T12:00:00.000Z."""

    end_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndDate")
    """The end date for the metric point. The ending time must be formatted as yyyy-mm-ddThh:mm:ss. For example,
    2022-06-12T12:00:00.000Z."""

    value: Optional[float] = Field(default=UNSET, alias="Value")
    status: Optional[str] = Field(default=UNSET, alias="Status")
    """The status of the metric point."""


class MetricPointDict(TypedDict):
    start_date: NotRequired[RFC3339DateTime]
    end_date: NotRequired[RFC3339DateTime]
    value: NotRequired[float]
    status: NotRequired[str]
