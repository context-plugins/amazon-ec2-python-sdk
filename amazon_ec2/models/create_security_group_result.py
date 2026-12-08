from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class CreateSecurityGroupResult(SdkBaseModel):
    group_id: Optional[str] = Field(default=UNSET, alias="GroupId")
    """The ID of the security group."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags assigned to the security group."""

    security_group_arn: Optional[str] = Field(default=UNSET, alias="SecurityGroupArn")
    """The security group ARN."""


class CreateSecurityGroupResultDict(TypedDict):
    group_id: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    security_group_arn: NotRequired[str]
