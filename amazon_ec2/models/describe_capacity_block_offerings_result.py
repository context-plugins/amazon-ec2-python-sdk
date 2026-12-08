from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_block_offering import CapacityBlockOffering, CapacityBlockOfferingDict


class DescribeCapacityBlockOfferingsResult(SdkBaseModel):
    capacity_block_offerings: Optional[list[CapacityBlockOffering]] = Field(
        default=UNSET, alias="CapacityBlockOfferings"
    )
    """The recommended Capacity Block offering for the dates specified."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeCapacityBlockOfferingsResultDict(TypedDict):
    capacity_block_offerings: NotRequired[list[CapacityBlockOfferingDict]]
    next_token: NotRequired[str]
