from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .host import Host, HostDict


class DescribeHostsResult(SdkBaseModel):
    hosts: Optional[list[Host]] = Field(default=UNSET, alias="Hosts")
    """Information about the Dedicated Hosts."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeHostsResultDict(TypedDict):
    hosts: NotRequired[list[HostDict]]
    next_token: NotRequired[str]
