from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribePlacementGroupsRequest(SdkBaseModel):
    action: Literal["DescribePlacementGroups"] = Field(default="DescribePlacementGroups", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    group_ids: Optional[list[str]] = Field(default=UNSET, alias="GroupIds")
    """The IDs of the placement groups."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the operation, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    group_names: Optional[list[str]] = Field(default=UNSET, alias="GroupNames")
    """The names of the placement groups. Constraints: You can specify a name only if the placement group is owned by
    your account. If a placement group is shared with your account, specifying the name results in an error. You must
    use the GroupId parameter instead."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. group-name - The name of the placement group. group-arn - The Amazon Resource Name (ARN) of the
    placement group. spread-level - The spread level for the placement group (host | rack). state - The state of the
    placement group (pending | available | deleting | deleted). strategy - The strategy of the placement group (cluster
    | spread | partition | precision-time). tag: - The key/value combination of a tag assigned to the resource. Use the
    tag key in the filter name and the tag value as the filter value. For example, to find all resources that have a tag
    with the key Owner and the va"""


class ActionDescribePlacementGroupsRequestDict(TypedDict):
    action: Literal["DescribePlacementGroups"]
    version: Literal["2016-11-15"]
    group_ids: NotRequired[list[str]]
    dry_run: NotRequired[bool]
    group_names: NotRequired[list[str]]
    filters: NotRequired[list[FilterDict]]
