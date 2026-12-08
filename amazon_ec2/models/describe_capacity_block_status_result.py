from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_block_status import CapacityBlockStatus, CapacityBlockStatusDict


class DescribeCapacityBlockStatusResult(SdkBaseModel):
    capacity_block_statuses: Optional[list[CapacityBlockStatus]] = Field(default=UNSET, alias="CapacityBlockStatuses")
    """The availability of capacity for a Capacity Block."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeCapacityBlockStatusResultDict(TypedDict):
    capacity_block_statuses: NotRequired[list[CapacityBlockStatusDict]]
    next_token: NotRequired[str]
