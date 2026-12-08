from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionListImagesInRecycleBinRequest(SdkBaseModel):
    action: Literal["ListImagesInRecycleBin"] = Field(default="ListImagesInRecycleBin", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    image_ids: Optional[list[str]] = Field(default=UNSET, alias="ImageIds")
    """The IDs of the AMIs to list. Omit this parameter to list all of the AMIs that are in the Recycle Bin. You can
    specify up to 20 IDs in a single request."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned from a previous paginated request. Pagination continues from the end of the items returned by
    the previous request."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionListImagesInRecycleBinRequestDict(TypedDict):
    action: Literal["ListImagesInRecycleBin"]
    version: Literal["2016-11-15"]
    image_ids: NotRequired[list[str]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    dry_run: NotRequired[bool]
