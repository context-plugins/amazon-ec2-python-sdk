from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .internet_gateway_attachment import InternetGatewayAttachment, InternetGatewayAttachmentDict
from .tag_model import TagModel, TagModelDict


class InternetGateway(SdkBaseModel):
    attachments: Optional[list[InternetGatewayAttachment]] = Field(default=UNSET, alias="Attachments")
    """Any VPCs attached to the internet gateway."""

    internet_gateway_id: Optional[str] = Field(default=UNSET, alias="InternetGatewayId")
    """The ID of the internet gateway."""

    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The ID of the Amazon Web Services account that owns the internet gateway."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Any tags assigned to the internet gateway."""


class InternetGatewayDict(TypedDict):
    attachments: NotRequired[list[InternetGatewayAttachmentDict]]
    internet_gateway_id: NotRequired[str]
    owner_id: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
