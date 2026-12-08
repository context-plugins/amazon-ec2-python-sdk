from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeFastLaunchImagesRequest(SdkBaseModel):
    action: Literal["DescribeFastLaunchImages"] = Field(default="DescribeFastLaunchImages", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    image_ids: Optional[list[str]] = Field(default=UNSET, alias="ImageIds")
    """Specify one or more Windows AMI image IDs for the request."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """Use the following filters to streamline results. resource-type - The resource type for pre-provisioning. owner-id
    - The owner ID for the pre-provisioning resource. state - The current state of fast launching for the Windows
    AMI."""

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


class ActionDescribeFastLaunchImagesRequestDict(TypedDict):
    action: Literal["DescribeFastLaunchImages"]
    version: Literal["2016-11-15"]
    image_ids: NotRequired[list[str]]
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    dry_run: NotRequired[bool]
