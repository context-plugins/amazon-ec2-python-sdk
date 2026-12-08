from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .classic_link_dns_support import ClassicLinkDnsSupport, ClassicLinkDnsSupportDict


class DescribeVpcClassicLinkDnsSupportResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""

    vpcs: Optional[list[ClassicLinkDnsSupport]] = Field(default=UNSET, alias="Vpcs")
    """Information about the ClassicLink DNS support status of the VPCs."""


class DescribeVpcClassicLinkDnsSupportResultDict(TypedDict):
    next_token: NotRequired[str]
    vpcs: NotRequired[list[ClassicLinkDnsSupportDict]]
