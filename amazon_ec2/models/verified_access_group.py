from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict
from .verified_access_sse_specification_response import (
    VerifiedAccessSseSpecificationResponse,
    VerifiedAccessSseSpecificationResponseDict,
)


class VerifiedAccessGroup(SdkBaseModel):
    verified_access_group_id: Optional[str] = Field(default=UNSET, alias="VerifiedAccessGroupId")
    """The ID of the Verified Access group."""

    verified_access_instance_id: Optional[str] = Field(default=UNSET, alias="VerifiedAccessInstanceId")
    """The ID of the Amazon Web Services Verified Access instance."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the Amazon Web Services Verified Access group."""

    owner: Optional[str] = Field(default=UNSET, alias="Owner")
    """The Amazon Web Services account number that owns the group."""

    verified_access_group_arn: Optional[str] = Field(default=UNSET, alias="VerifiedAccessGroupArn")
    """The ARN of the Verified Access group."""

    creation_time: Optional[str] = Field(default=UNSET, alias="CreationTime")
    """The creation time."""

    last_updated_time: Optional[str] = Field(default=UNSET, alias="LastUpdatedTime")
    """The last updated time."""

    deletion_time: Optional[str] = Field(default=UNSET, alias="DeletionTime")
    """The deletion time."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags."""

    sse_specification: Optional[VerifiedAccessSseSpecificationResponse] = Field(default=UNSET, alias="SseSpecification")


class VerifiedAccessGroupDict(TypedDict):
    verified_access_group_id: NotRequired[str]
    verified_access_instance_id: NotRequired[str]
    description: NotRequired[str]
    owner: NotRequired[str]
    verified_access_group_arn: NotRequired[str]
    creation_time: NotRequired[str]
    last_updated_time: NotRequired[str]
    deletion_time: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    sse_specification: NotRequired[VerifiedAccessSseSpecificationResponseDict]
