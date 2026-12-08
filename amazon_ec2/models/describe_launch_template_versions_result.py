from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .launch_template_version import LaunchTemplateVersion, LaunchTemplateVersionDict


class DescribeLaunchTemplateVersionsResult(SdkBaseModel):
    launch_template_versions: Optional[list[LaunchTemplateVersion]] = Field(
        default=UNSET, alias="LaunchTemplateVersions"
    )
    """Information about the launch template versions."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeLaunchTemplateVersionsResultDict(TypedDict):
    launch_template_versions: NotRequired[list[LaunchTemplateVersionDict]]
    next_token: NotRequired[str]
