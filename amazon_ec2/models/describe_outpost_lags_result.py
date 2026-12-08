from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .outpost_lag import OutpostLag, OutpostLagDict


class DescribeOutpostLagsResult(SdkBaseModel):
    outpost_lags: Optional[list[OutpostLag]] = Field(default=UNSET, alias="OutpostLags")
    """The Outpost LAGs."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeOutpostLagsResultDict(TypedDict):
    outpost_lags: NotRequired[list[OutpostLagDict]]
    next_token: NotRequired[str]
