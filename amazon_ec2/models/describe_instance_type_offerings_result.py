from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_type_offering import InstanceTypeOffering, InstanceTypeOfferingDict


class DescribeInstanceTypeOfferingsResult(SdkBaseModel):
    instance_type_offerings: Optional[list[InstanceTypeOffering]] = Field(default=UNSET, alias="InstanceTypeOfferings")
    """The instance types offered in the location."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""


class DescribeInstanceTypeOfferingsResultDict(TypedDict):
    instance_type_offerings: NotRequired[list[InstanceTypeOfferingDict]]
    next_token: NotRequired[str]
