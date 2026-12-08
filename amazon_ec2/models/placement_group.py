from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.spread_level_placement_group import SpreadLevelPlacementGroupOrStr
from .enums.state_amazon_elastic_compute_cloud_placement_group_api import (
    StateAmazonElasticComputeCloudPlacementGroupApiOrStr,
)
from .enums.strategy import StrategyOrStr
from .operator_response import OperatorResponse, OperatorResponseDict
from .tag_model import TagModel, TagModelDict


class PlacementGroup(SdkBaseModel):
    group_name: Optional[str] = Field(default=UNSET, alias="GroupName")
    """The name of the placement group."""

    state: Optional[StateAmazonElasticComputeCloudPlacementGroupApiOrStr] = Field(default=UNSET, alias="State")
    """The state of the placement group."""

    strategy: Optional[StrategyOrStr] = Field(default=UNSET, alias="Strategy")
    """The placement strategy."""

    partition_count: Optional[int] = Field(default=UNSET, alias="PartitionCount")
    """The number of partitions. Valid only if strategy is set to partition."""

    group_id: Optional[str] = Field(default=UNSET, alias="GroupId")
    """The ID of the placement group."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Any tags applied to the placement group."""

    group_arn: Optional[str] = Field(default=UNSET, alias="GroupArn")
    """The Amazon Resource Name (ARN) of the placement group."""

    spread_level: Optional[SpreadLevelPlacementGroupOrStr] = Field(default=UNSET, alias="SpreadLevel")
    """The spread level for the placement group. Only Outpost placement groups can be spread across hosts."""

    linked_group_id: Optional[str] = Field(default=UNSET, alias="LinkedGroupId")
    """Reserved for future use."""

    operator: Optional[OperatorResponse] = Field(default=UNSET, alias="Operator")
    parent_group_id: Optional[str] = Field(default=UNSET, alias="ParentGroupId")
    """The ID of the parent placement group."""


class PlacementGroupDict(TypedDict):
    group_name: NotRequired[str]
    state: NotRequired[StateAmazonElasticComputeCloudPlacementGroupApiOrStr]
    strategy: NotRequired[StrategyOrStr]
    partition_count: NotRequired[int]
    group_id: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    group_arn: NotRequired[str]
    spread_level: NotRequired[SpreadLevelPlacementGroupOrStr]
    linked_group_id: NotRequired[str]
    operator: NotRequired[OperatorResponseDict]
    parent_group_id: NotRequired[str]
