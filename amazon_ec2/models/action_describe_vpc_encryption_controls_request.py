from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeVpcEncryptionControlsRequest(SdkBaseModel):
    action: Literal["DescribeVpcEncryptionControls"] = Field(default="DescribeVpcEncryptionControls", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters to apply to the request."""

    vpc_encryption_control_ids: Optional[list[str]] = Field(default=UNSET, alias="VpcEncryptionControlIds")
    """The IDs of the VPC Encryption Control configurations to describe."""

    vpc_ids: Optional[list[str]] = Field(default=UNSET, alias="VpcIds")
    """The IDs of the VPCs to describe encryption control configurations for."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned from a previous paginated request. Pagination continues from the end of the items returned by
    the previous request."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination."""


class ActionDescribeVpcEncryptionControlsRequestDict(TypedDict):
    action: Literal["DescribeVpcEncryptionControls"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    filters: NotRequired[list[FilterDict]]
    vpc_encryption_control_ids: NotRequired[list[str]]
    vpc_ids: NotRequired[list[str]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
