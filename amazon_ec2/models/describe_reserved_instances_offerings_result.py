from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .reserved_instances_offering import ReservedInstancesOffering, ReservedInstancesOfferingDict


class DescribeReservedInstancesOfferingsResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""

    reserved_instances_offerings: Optional[list[ReservedInstancesOffering]] = Field(
        default=UNSET, alias="ReservedInstancesOfferings"
    )
    """A list of Reserved Instances offerings."""


class DescribeReservedInstancesOfferingsResultDict(TypedDict):
    next_token: NotRequired[str]
    reserved_instances_offerings: NotRequired[list[ReservedInstancesOfferingDict]]
