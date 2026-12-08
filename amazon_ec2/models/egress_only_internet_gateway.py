from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .internet_gateway_attachment import InternetGatewayAttachment, InternetGatewayAttachmentDict
from .tag_model import TagModel, TagModelDict


class EgressOnlyInternetGateway(SdkBaseModel):
    attachments: Optional[list[InternetGatewayAttachment]] = Field(default=UNSET, alias="Attachments")
    """Information about the attachment of the egress-only internet gateway."""

    egress_only_internet_gateway_id: Optional[str] = Field(default=UNSET, alias="EgressOnlyInternetGatewayId")
    """The ID of the egress-only internet gateway."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags assigned to the egress-only internet gateway."""


class EgressOnlyInternetGatewayDict(TypedDict):
    attachments: NotRequired[list[InternetGatewayAttachmentDict]]
    egress_only_internet_gateway_id: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
