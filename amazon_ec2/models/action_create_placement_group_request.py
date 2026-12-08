from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.spread_level import SpreadLevelOrStr
from .enums.strategy import StrategyOrStr
from .operator_request import OperatorRequest, OperatorRequestDict
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreatePlacementGroupRequest(SdkBaseModel):
    action: Literal["CreatePlacementGroup"] = Field(default="CreatePlacementGroup", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    partition_count: Optional[int] = Field(default=UNSET, alias="PartitionCount")
    """The number of partitions. Valid only when Strategy is set to partition."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply to the new placement group."""

    spread_level: Optional[SpreadLevelOrStr] = Field(default=UNSET, alias="SpreadLevel")
    """Determines how placement groups spread instances. Host – You can use host only with Outpost placement groups.
    Rack – No usage restrictions."""

    linked_group_id: Optional[str] = Field(default=UNSET, alias="LinkedGroupId")
    """Reserved for future use."""

    operator: Optional[OperatorRequest] = Field(default=UNSET, alias="Operator")
    parent_group_id: Optional[str] = Field(default=UNSET, alias="ParentGroupId")
    """The ID of a parent placement group. Valid only when Strategy is set to cluster."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the operation, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    group_name: Optional[str] = Field(default=UNSET, alias="GroupName")
    """A name for the placement group. Must be unique within the scope of your account for the Region. Constraints: Up
    to 255 ASCII characters"""

    strategy: Optional[StrategyOrStr] = Field(default=UNSET, alias="Strategy")
    """The placement strategy."""


class ActionCreatePlacementGroupRequestDict(TypedDict):
    action: Literal["CreatePlacementGroup"]
    version: Literal["2016-11-15"]
    partition_count: NotRequired[int]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    spread_level: NotRequired[SpreadLevelOrStr]
    linked_group_id: NotRequired[str]
    operator: NotRequired[OperatorRequestDict]
    parent_group_id: NotRequired[str]
    dry_run: NotRequired[bool]
    group_name: NotRequired[str]
    strategy: NotRequired[StrategyOrStr]
