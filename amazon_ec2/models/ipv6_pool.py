from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pool_cidr_block import PoolCidrBlock, PoolCidrBlockDict
from .tag_model import TagModel, TagModelDict


class Ipv6Pool(SdkBaseModel):
    pool_id: Optional[str] = Field(default=UNSET, alias="PoolId")
    """The ID of the address pool."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description for the address pool."""

    pool_cidr_blocks: Optional[list[PoolCidrBlock]] = Field(default=UNSET, alias="PoolCidrBlocks")
    """The CIDR blocks for the address pool."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Any tags for the address pool."""


class Ipv6PoolDict(TypedDict):
    pool_id: NotRequired[str]
    description: NotRequired[str]
    pool_cidr_blocks: NotRequired[list[PoolCidrBlockDict]]
    tags: NotRequired[list[TagModelDict]]
