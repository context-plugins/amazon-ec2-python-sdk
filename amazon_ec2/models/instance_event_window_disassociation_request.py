from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class InstanceEventWindowDisassociationRequest(SdkBaseModel):
    instance_ids: Optional[list[str]] = Field(default=UNSET, alias="InstanceIds")
    """The IDs of the instances to disassociate from the event window."""

    instance_tags: Optional[list[TagModel]] = Field(default=UNSET, alias="InstanceTags")
    """The instance tags to disassociate from the event window. Any instances associated with the tags will be
    disassociated from the event window."""

    dedicated_host_ids: Optional[list[str]] = Field(default=UNSET, alias="DedicatedHostIds")
    """The IDs of the Dedicated Hosts to disassociate from the event window."""


class InstanceEventWindowDisassociationRequestDict(TypedDict):
    instance_ids: NotRequired[list[str]]
    instance_tags: NotRequired[list[TagModelDict]]
    dedicated_host_ids: NotRequired[list[str]]
