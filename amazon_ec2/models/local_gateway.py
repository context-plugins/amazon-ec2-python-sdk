from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class LocalGateway(SdkBaseModel):
    local_gateway_id: Optional[str] = Field(default=UNSET, alias="LocalGatewayId")
    """The ID of the local gateway."""

    outpost_arn: Optional[str] = Field(default=UNSET, alias="OutpostArn")
    """The Amazon Resource Name (ARN) of the Outpost."""

    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The ID of the Amazon Web Services account that owns the local gateway."""

    state: Optional[str] = Field(default=UNSET, alias="State")
    """The state of the local gateway."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags assigned to the local gateway."""


class LocalGatewayDict(TypedDict):
    local_gateway_id: NotRequired[str]
    outpost_arn: NotRequired[str]
    owner_id: NotRequired[str]
    state: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
