from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class InstanceEventWindowAssociationRequest(SdkBaseModel):
    instance_ids: Optional[list[str]] = Field(default=UNSET, alias="InstanceIds")
    """The IDs of the instances to associate with the event window. If the instance is on a Dedicated Host, you can't
    specify the Instance ID parameter; you must use the Dedicated Host ID parameter."""

    instance_tags: Optional[list[TagModel]] = Field(default=UNSET, alias="InstanceTags")
    """The instance tags to associate with the event window. Any instances associated with the tags will be associated
    with the event window. Note that while you can't create tag keys beginning with aws:, you can specify existing
    Amazon Web Services managed tag keys (with the aws: prefix) when specifying them as targets to associate with the
    event window."""

    dedicated_host_ids: Optional[list[str]] = Field(default=UNSET, alias="DedicatedHostIds")
    """The IDs of the Dedicated Hosts to associate with the event window."""


class InstanceEventWindowAssociationRequestDict(TypedDict):
    instance_ids: NotRequired[list[str]]
    instance_tags: NotRequired[list[TagModelDict]]
    dedicated_host_ids: NotRequired[list[str]]
