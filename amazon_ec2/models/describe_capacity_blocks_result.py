from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_block import CapacityBlock, CapacityBlockDict


class DescribeCapacityBlocksResult(SdkBaseModel):
    capacity_blocks: Optional[list[CapacityBlock]] = Field(default=UNSET, alias="CapacityBlocks")
    """The Capacity Blocks."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeCapacityBlocksResultDict(TypedDict):
    capacity_blocks: NotRequired[list[CapacityBlockDict]]
    next_token: NotRequired[str]
