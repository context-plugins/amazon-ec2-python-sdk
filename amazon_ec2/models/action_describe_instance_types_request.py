from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.instance_type_variant_bbizvl import InstanceTypeVariantBbizvlOrStr
from .filter import Filter, FilterDict


class ActionDescribeInstanceTypesRequest(SdkBaseModel):
    action: Literal["DescribeInstanceTypes"] = Field(default="DescribeInstanceTypes", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    instance_types: Optional[list[InstanceTypeVariantBbizvlOrStr]] = Field(default=UNSET, alias="InstanceTypes")
    """The instance types."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters. Filter names and values are case-sensitive. auto-recovery-supported - Indicates whether
    Amazon CloudWatch action based recovery is supported (true | false). bare-metal - Indicates whether it is a bare
    metal instance type (true | false). burstable-performance-supported - Indicates whether the instance type is a
    burstable performance T instance type (true | false). current-generation - Indicates whether this instance type is
    the latest generation instance type of an instance family (true | false). dedicated-hosts-supported - Indicates
    whether the instance type supports Dedic"""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned from a previous paginated request. Pagination continues from the end of the items returned by
    the previous request."""

    include_unsupported_in_region: Optional[bool] = Field(default=UNSET, alias="IncludeUnsupportedInRegion")
    """If true, the response includes instance types that are not supported in the current Region, in addition to the
    supported types. Default: false."""


class ActionDescribeInstanceTypesRequestDict(TypedDict):
    action: Literal["DescribeInstanceTypes"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    instance_types: NotRequired[list[InstanceTypeVariantBbizvlOrStr]]
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    include_unsupported_in_region: NotRequired[bool]
