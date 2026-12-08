from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipam import Ipam, IpamDict


class DescribeIpamsResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""

    ipams: Optional[list[Ipam]] = Field(default=UNSET, alias="Ipams")
    """Information about the IPAMs."""


class DescribeIpamsResultDict(TypedDict):
    next_token: NotRequired[str]
    ipams: NotRequired[list[IpamDict]]
