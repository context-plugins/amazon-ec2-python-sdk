from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .launch_template import LaunchTemplate, LaunchTemplateDict


class DescribeLaunchTemplatesResult(SdkBaseModel):
    launch_templates: Optional[list[LaunchTemplate]] = Field(default=UNSET, alias="LaunchTemplates")
    """Information about the launch templates."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeLaunchTemplatesResultDict(TypedDict):
    launch_templates: NotRequired[list[LaunchTemplateDict]]
    next_token: NotRequired[str]
