from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .verified_access_instance import VerifiedAccessInstance, VerifiedAccessInstanceDict


class DescribeVerifiedAccessInstancesResult(SdkBaseModel):
    verified_access_instances: Optional[list[VerifiedAccessInstance]] = Field(
        default=UNSET, alias="VerifiedAccessInstances"
    )
    """Details about the Verified Access instances."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeVerifiedAccessInstancesResultDict(TypedDict):
    verified_access_instances: NotRequired[list[VerifiedAccessInstanceDict]]
    next_token: NotRequired[str]
