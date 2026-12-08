from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDescribeVpcClassicLinkDnsSupportRequest(SdkBaseModel):
    action: Literal["DescribeVpcClassicLinkDnsSupport"] = Field(
        default="DescribeVpcClassicLinkDnsSupport", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    vpc_ids: Optional[list[str]] = Field(default=UNSET, alias="VpcIds")
    """The IDs of the VPCs."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned from a previous paginated request. Pagination continues from the end of the items returned by
    the previous request."""


class ActionDescribeVpcClassicLinkDnsSupportRequestDict(TypedDict):
    action: Literal["DescribeVpcClassicLinkDnsSupport"]
    version: Literal["2016-11-15"]
    vpc_ids: NotRequired[list[str]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
