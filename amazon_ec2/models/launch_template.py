from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .operator_response import OperatorResponse, OperatorResponseDict
from .tag_model import TagModel, TagModelDict


class LaunchTemplate(SdkBaseModel):
    launch_template_id: Optional[str] = Field(default=UNSET, alias="LaunchTemplateId")
    """The ID of the launch template."""

    launch_template_name: Optional[str] = Field(default=UNSET, alias="LaunchTemplateName")
    """The name of the launch template."""

    create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateTime")
    """The time launch template was created."""

    created_by: Optional[str] = Field(default=UNSET, alias="CreatedBy")
    """The principal that created the launch template."""

    default_version_number: Optional[int] = Field(default=UNSET, alias="DefaultVersionNumber")
    """The version number of the default version of the launch template."""

    latest_version_number: Optional[int] = Field(default=UNSET, alias="LatestVersionNumber")
    """The version number of the latest version of the launch template."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags for the launch template."""

    operator: Optional[OperatorResponse] = Field(default=UNSET, alias="Operator")


class LaunchTemplateDict(TypedDict):
    launch_template_id: NotRequired[str]
    launch_template_name: NotRequired[str]
    create_time: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
    default_version_number: NotRequired[int]
    latest_version_number: NotRequired[int]
    tags: NotRequired[list[TagModelDict]]
    operator: NotRequired[OperatorResponseDict]
