from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_block_extension_offering import CapacityBlockExtensionOffering, CapacityBlockExtensionOfferingDict


class DescribeCapacityBlockExtensionOfferingsResult(SdkBaseModel):
    capacity_block_extension_offerings: Optional[list[CapacityBlockExtensionOffering]] = Field(
        default=UNSET, alias="CapacityBlockExtensionOfferings"
    )
    """The recommended Capacity Block extension offerings for the dates specified."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeCapacityBlockExtensionOfferingsResultDict(TypedDict):
    capacity_block_extension_offerings: NotRequired[list[CapacityBlockExtensionOfferingDict]]
    next_token: NotRequired[str]
