from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DnsEntry(SdkBaseModel):
    dns_name: Optional[str] = Field(default=UNSET, alias="DnsName")
    """The DNS name."""

    hosted_zone_id: Optional[str] = Field(default=UNSET, alias="HostedZoneId")
    """The ID of the private hosted zone."""


class DnsEntryDict(TypedDict):
    dns_name: NotRequired[str]
    hosted_zone_id: NotRequired[str]
