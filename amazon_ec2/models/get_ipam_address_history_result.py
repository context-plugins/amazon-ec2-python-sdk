from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipam_address_history_record import IpamAddressHistoryRecord, IpamAddressHistoryRecordDict


class GetIpamAddressHistoryResult(SdkBaseModel):
    history_records: Optional[list[IpamAddressHistoryRecord]] = Field(default=UNSET, alias="HistoryRecords")
    """A historical record for a CIDR within an IPAM scope. If the CIDR is associated with an EC2 instance, you will see
    an object in the response for the instance and one for the network interface."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class GetIpamAddressHistoryResultDict(TypedDict):
    history_records: NotRequired[list[IpamAddressHistoryRecordDict]]
    next_token: NotRequired[str]
