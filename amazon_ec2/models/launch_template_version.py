from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .operator_response import OperatorResponse, OperatorResponseDict
from .response_launch_template_data import ResponseLaunchTemplateData, ResponseLaunchTemplateDataDict


class LaunchTemplateVersion(SdkBaseModel):
    launch_template_id: Optional[str] = Field(default=UNSET, alias="LaunchTemplateId")
    """The ID of the launch template."""

    launch_template_name: Optional[str] = Field(default=UNSET, alias="LaunchTemplateName")
    """The name of the launch template."""

    version_number: Optional[int] = Field(default=UNSET, alias="VersionNumber")
    """The version number."""

    version_description: Optional[str] = Field(default=UNSET, alias="VersionDescription")
    """The description for the version."""

    create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateTime")
    """The time the version was created."""

    created_by: Optional[str] = Field(default=UNSET, alias="CreatedBy")
    """The principal that created the version."""

    default_version: Optional[bool] = Field(default=UNSET, alias="DefaultVersion")
    """Indicates whether the version is the default version."""

    launch_template_data: Optional[ResponseLaunchTemplateData] = Field(default=UNSET, alias="LaunchTemplateData")
    operator: Optional[OperatorResponse] = Field(default=UNSET, alias="Operator")


class LaunchTemplateVersionDict(TypedDict):
    launch_template_id: NotRequired[str]
    launch_template_name: NotRequired[str]
    version_number: NotRequired[int]
    version_description: NotRequired[str]
    create_time: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
    default_version: NotRequired[bool]
    launch_template_data: NotRequired[ResponseLaunchTemplateDataDict]
    operator: NotRequired[OperatorResponseDict]
