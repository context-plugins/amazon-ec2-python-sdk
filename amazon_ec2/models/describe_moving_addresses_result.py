from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .moving_address_status import MovingAddressStatus, MovingAddressStatusDict


class DescribeMovingAddressesResult(SdkBaseModel):
    moving_address_statuses: Optional[list[MovingAddressStatus]] = Field(default=UNSET, alias="MovingAddressStatuses")
    """The status for each Elastic IP address."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeMovingAddressesResultDict(TypedDict):
    moving_address_statuses: NotRequired[list[MovingAddressStatusDict]]
    next_token: NotRequired[str]
