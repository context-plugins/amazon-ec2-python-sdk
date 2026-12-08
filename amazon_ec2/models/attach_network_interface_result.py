from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AttachNetworkInterfaceResult(SdkBaseModel):
    attachment_id: Optional[str] = Field(default=UNSET, alias="AttachmentId")
    """The ID of the network interface attachment."""

    network_card_index: Optional[int] = Field(default=UNSET, alias="NetworkCardIndex")
    """The index of the network card."""


class AttachNetworkInterfaceResultDict(TypedDict):
    attachment_id: NotRequired[str]
    network_card_index: NotRequired[int]
