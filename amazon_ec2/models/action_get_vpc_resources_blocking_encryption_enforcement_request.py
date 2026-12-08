from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionGetVpcResourcesBlockingEncryptionEnforcementRequest(SdkBaseModel):
    action: Literal["GetVpcResourcesBlockingEncryptionEnforcement"] = Field(
        default="GetVpcResourcesBlockingEncryptionEnforcement", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    vpc_id: str = Field(alias="VpcId")
    """The ID of the VPC to check for resources blocking encryption enforcement."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned from a previous paginated request. Pagination continues from the end of the items returned by
    the previous request."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionGetVpcResourcesBlockingEncryptionEnforcementRequestDict(TypedDict):
    action: Literal["GetVpcResourcesBlockingEncryptionEnforcement"]
    version: Literal["2016-11-15"]
    vpc_id: str
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    dry_run: NotRequired[bool]
