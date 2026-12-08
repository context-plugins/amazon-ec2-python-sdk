from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .group_identifier import GroupIdentifier, GroupIdentifierDict
from .tag_model import TagModel, TagModelDict


class ClassicLinkInstance(SdkBaseModel):
    groups: Optional[list[GroupIdentifier]] = Field(default=UNSET, alias="Groups")
    """The security groups."""

    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of the instance."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Any tags assigned to the instance."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The ID of the VPC."""


class ClassicLinkInstanceDict(TypedDict):
    groups: NotRequired[list[GroupIdentifierDict]]
    instance_id: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    vpc_id: NotRequired[str]
