from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeImagesRequest(SdkBaseModel):
    action: Literal["DescribeImages"] = Field(default="DescribeImages", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    executable_users: Optional[list[str]] = Field(default=UNSET, alias="ExecutableUsers")
    """Scopes the images by users with explicit launch permissions. Specify an Amazon Web Services account ID, self (the
    sender of the request), or all (public AMIs). If you specify an Amazon Web Services account ID that is not your own,
    only AMIs shared with that specific Amazon Web Services account ID are returned. However, AMIs that are shared with
    the account’s organization or organizational unit (OU) are not returned. If you specify self or your own Amazon Web
    Services account ID, AMIs shared with your account are returned. In addition, AMIs that are shared with the
    organization or OU of which y"""

    image_ids: Optional[list[str]] = Field(default=UNSET, alias="ImageIds")
    """The image IDs. Default: Describes all images available to you."""

    owners: Optional[list[str]] = Field(default=UNSET, alias="Owners")
    """Scopes the results to images with the specified owners. You can specify a combination of Amazon Web Services
    account IDs, self, amazon, aws-backup-vault, and aws-marketplace. If you omit this parameter, the results include
    all images for which you have launch permissions, regardless of ownership."""

    include_deprecated: Optional[bool] = Field(default=UNSET, alias="IncludeDeprecated")
    """Specifies whether to include deprecated AMIs. Default: No deprecated AMIs are included in the response. If you
    are the AMI owner, all deprecated AMIs appear in the response regardless of what you specify for this parameter."""

    include_disabled: Optional[bool] = Field(default=UNSET, alias="IncludeDisabled")
    """Specifies whether to include disabled AMIs. Default: No disabled AMIs are included in the response."""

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

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. architecture - The image architecture (i386 | x86_64 | arm64 | x86_64_mac | arm64_mac).
    block-device-mapping.delete-on-termination - A Boolean value that indicates whether the Amazon EBS volume is deleted
    on instance termination. block-device-mapping.device-name - The device name specified in the block device mapping
    (for example, /dev/sdh or xvdh). block-device-mapping.snapshot-id - The ID of the snapshot used for the Amazon EBS
    volume. block-device-mapping.volume-size - The volume size of the Amazon EBS volume, in GiB.
    block-device-mapping.volume-type - The volume type of the Am"""


class ActionDescribeImagesRequestDict(TypedDict):
    action: Literal["DescribeImages"]
    version: Literal["2016-11-15"]
    executable_users: NotRequired[list[str]]
    image_ids: NotRequired[list[str]]
    owners: NotRequired[list[str]]
    include_deprecated: NotRequired[bool]
    include_disabled: NotRequired[bool]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    dry_run: NotRequired[bool]
    filters: NotRequired[list[FilterDict]]
