from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetVpnConnectionDeviceTypesRequest(SdkBaseModel):
    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results returned by GetVpnConnectionDeviceTypes in paginated output. When this parameter is
    used, GetVpnConnectionDeviceTypes only returns MaxResults results in a single page along with a NextToken response
    element. The remaining results of the initial request can be seen by sending another GetVpnConnectionDeviceTypes
    request with the returned NextToken value. This value can be between 200 and 1000. If this parameter is not used,
    then GetVpnConnectionDeviceTypes returns all results."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The NextToken value returned from a previous paginated GetVpnConnectionDeviceTypes request where MaxResults was
    used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results
    that returned the NextToken value. This value is null when there are no more results to return."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class GetVpnConnectionDeviceTypesRequestDict(TypedDict):
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    dry_run: NotRequired[bool]
