from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeIpamExternalResourceVerificationTokensRequest(SdkBaseModel):
    action: Literal["DescribeIpamExternalResourceVerificationTokens"] = Field(
        default="DescribeIpamExternalResourceVerificationTokens", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters for the request. For more information about filtering, see Filtering CLI output. Available
    filters: ipam-arn ipam-external-resource-verification-token-arn ipam-external-resource-verification-token-id ipam-id
    ipam-region state status token-name token-value"""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of tokens to return in one page of results."""

    ipam_external_resource_verification_token_ids: Optional[list[str]] = Field(
        default=UNSET, alias="IpamExternalResourceVerificationTokenIds"
    )
    """Verification token IDs."""


class ActionDescribeIpamExternalResourceVerificationTokensRequestDict(TypedDict):
    action: Literal["DescribeIpamExternalResourceVerificationTokens"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    filters: NotRequired[list[FilterDict]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    ipam_external_resource_verification_token_ids: NotRequired[list[str]]
