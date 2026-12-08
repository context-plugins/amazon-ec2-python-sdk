from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class CoipPool(SdkBaseModel):
    pool_id: Optional[str] = Field(default=UNSET, alias="PoolId")
    """The ID of the address pool."""

    pool_cidrs: Optional[list[str]] = Field(default=UNSET, alias="PoolCidrs")
    """The address ranges of the address pool."""

    local_gateway_route_table_id: Optional[str] = Field(default=UNSET, alias="LocalGatewayRouteTableId")
    """The ID of the local gateway route table."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags."""

    pool_arn: Optional[str] = Field(default=UNSET, alias="PoolArn")
    """The ARN of the address pool."""


class CoipPoolDict(TypedDict):
    pool_id: NotRequired[str]
    pool_cidrs: NotRequired[list[str]]
    local_gateway_route_table_id: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    pool_arn: NotRequired[str]
