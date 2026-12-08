from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpc_block_public_access_exclusion import VpcBlockPublicAccessExclusion, VpcBlockPublicAccessExclusionDict


class DescribeVpcBlockPublicAccessExclusionsResult(SdkBaseModel):
    vpc_block_public_access_exclusions: Optional[list[VpcBlockPublicAccessExclusion]] = Field(
        default=UNSET, alias="VpcBlockPublicAccessExclusions"
    )
    """Details related to the exclusions."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""


class DescribeVpcBlockPublicAccessExclusionsResultDict(TypedDict):
    vpc_block_public_access_exclusions: NotRequired[list[VpcBlockPublicAccessExclusionDict]]
    next_token: NotRequired[str]
