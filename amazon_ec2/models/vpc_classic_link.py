from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class VpcClassicLink(SdkBaseModel):
    classic_link_enabled: Optional[bool] = Field(default=UNSET, alias="ClassicLinkEnabled")
    """Indicates whether the VPC is enabled for ClassicLink."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Any tags assigned to the VPC."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The ID of the VPC."""


class VpcClassicLinkDict(TypedDict):
    classic_link_enabled: NotRequired[bool]
    tags: NotRequired[list[TagModelDict]]
    vpc_id: NotRequired[str]
