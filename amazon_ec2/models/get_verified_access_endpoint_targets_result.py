from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .verified_access_endpoint_target import VerifiedAccessEndpointTarget, VerifiedAccessEndpointTargetDict


class GetVerifiedAccessEndpointTargetsResult(SdkBaseModel):
    verified_access_endpoint_targets: Optional[list[VerifiedAccessEndpointTarget]] = Field(
        default=UNSET, alias="VerifiedAccessEndpointTargets"
    )
    """The Verified Access targets."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class GetVerifiedAccessEndpointTargetsResultDict(TypedDict):
    verified_access_endpoint_targets: NotRequired[list[VerifiedAccessEndpointTargetDict]]
    next_token: NotRequired[str]
