from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .byoasn import Byoasn, ByoasnDict


class DescribeIpamByoasnResult(SdkBaseModel):
    byoasns: Optional[list[Byoasn]] = Field(default=UNSET, alias="Byoasns")
    """ASN and BYOIP CIDR associations."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeIpamByoasnResultDict(TypedDict):
    byoasns: NotRequired[list[ByoasnDict]]
    next_token: NotRequired[str]
