from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeSpotInstanceRequestsRequest(SdkBaseModel):
    action: Literal["DescribeSpotInstanceRequests"] = Field(default="DescribeSpotInstanceRequests", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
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

    spot_instance_request_ids: Optional[list[str]] = Field(default=UNSET, alias="SpotInstanceRequestIds")
    """The IDs of the Spot Instance requests."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. availability-zone-group - The Availability Zone group. create-time - The time stamp when the Spot
    Instance request was created. fault-code - The fault code related to the request. fault-message - The fault message
    related to the request. instance-id - The ID of the instance that fulfilled the request. launch-group - The Spot
    Instance launch group. launch.block-device-mapping.delete-on-termination - Indicates whether the EBS volume is
    deleted on instance termination. launch.block-device-mapping.device-name - The device name for the volume in the
    block device mapping (for example, /"""


class ActionDescribeSpotInstanceRequestsRequestDict(TypedDict):
    action: Literal["DescribeSpotInstanceRequests"]
    version: Literal["2016-11-15"]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    dry_run: NotRequired[bool]
    spot_instance_request_ids: NotRequired[list[str]]
    filters: NotRequired[list[FilterDict]]
