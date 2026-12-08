from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .mac_host import MacHost, MacHostDict


class DescribeMacHostsResult(SdkBaseModel):
    mac_hosts: Optional[list[MacHost]] = Field(default=UNSET, alias="MacHosts")
    """Information about the EC2 Mac Dedicated Hosts."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results."""


class DescribeMacHostsResultDict(TypedDict):
    mac_hosts: NotRequired[list[MacHostDict]]
    next_token: NotRequired[str]
