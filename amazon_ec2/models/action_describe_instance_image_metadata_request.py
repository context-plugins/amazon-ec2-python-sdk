from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeInstanceImageMetadataRequest(SdkBaseModel):
    action: Literal["DescribeInstanceImageMetadata"] = Field(default="DescribeInstanceImageMetadata", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. availability-zone - The name of the Availability Zone (for example, us-west-2a) or Local Zone (for
    example, us-west-2-lax-1b) of the instance. instance-id - The ID of the instance. image-allowed - A Boolean that
    indicates whether the image meets the criteria specified for Allowed AMIs. instance-state-name - The state of the
    instance (pending | running | shutting-down | terminated | stopping | stopped). instance-type - The type of instance
    (for example, t3.micro). launch-time - The time when the instance was launched, in the ISO 8601 format in the UTC
    time zone (YYYY-MM-DDThh:mm:ss"""

    instance_ids: Optional[list[str]] = Field(default=UNSET, alias="InstanceIds")
    """The instance IDs. If you don't specify an instance ID or filters, the output includes information for all
    instances."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination. Default: 1000"""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned from a previous paginated request. Pagination continues from the end of the items returned by
    the previous request."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDescribeInstanceImageMetadataRequestDict(TypedDict):
    action: Literal["DescribeInstanceImageMetadata"]
    version: Literal["2016-11-15"]
    filters: NotRequired[list[FilterDict]]
    instance_ids: NotRequired[list[str]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    dry_run: NotRequired[bool]
