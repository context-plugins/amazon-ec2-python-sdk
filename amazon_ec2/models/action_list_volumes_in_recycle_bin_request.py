from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionListVolumesInRecycleBinRequest(SdkBaseModel):
    action: Literal["ListVolumesInRecycleBin"] = Field(default="ListVolumesInRecycleBin", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    volume_ids: Optional[list[str]] = Field(default=UNSET, alias="VolumeIds")
    """The IDs of the volumes to list. Omit this parameter to list all of the volumes that are in the Recycle Bin."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination. Valid range: 5 - 500"""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned from a previous paginated request. Pagination continues from the end of the items returned by
    the previous request."""


class ActionListVolumesInRecycleBinRequestDict(TypedDict):
    action: Literal["ListVolumesInRecycleBin"]
    version: Literal["2016-11-15"]
    volume_ids: NotRequired[list[str]]
    dry_run: NotRequired[bool]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
