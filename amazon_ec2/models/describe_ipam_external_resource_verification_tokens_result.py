from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipam_external_resource_verification_token import (
    IpamExternalResourceVerificationToken,
    IpamExternalResourceVerificationTokenDict,
)


class DescribeIpamExternalResourceVerificationTokensResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""

    ipam_external_resource_verification_tokens: Optional[list[IpamExternalResourceVerificationToken]] = Field(
        default=UNSET, alias="IpamExternalResourceVerificationTokens"
    )
    """Verification tokens."""


class DescribeIpamExternalResourceVerificationTokensResultDict(TypedDict):
    next_token: NotRequired[str]
    ipam_external_resource_verification_tokens: NotRequired[list[IpamExternalResourceVerificationTokenDict]]
