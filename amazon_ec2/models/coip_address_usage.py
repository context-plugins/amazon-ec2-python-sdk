from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CoipAddressUsage(SdkBaseModel):
    allocation_id: Optional[str] = Field(default=UNSET, alias="AllocationId")
    """The allocation ID of the address."""

    aws_account_id: Optional[str] = Field(default=UNSET, alias="AwsAccountId")
    """The Amazon Web Services account ID."""

    aws_service: Optional[str] = Field(default=UNSET, alias="AwsService")
    """The Amazon Web Services service."""

    co_ip: Optional[str] = Field(default=UNSET, alias="CoIp")
    """The customer-owned IP address."""


class CoipAddressUsageDict(TypedDict):
    allocation_id: NotRequired[str]
    aws_account_id: NotRequired[str]
    aws_service: NotRequired[str]
    co_ip: NotRequired[str]
