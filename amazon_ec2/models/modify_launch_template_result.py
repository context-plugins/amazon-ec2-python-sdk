from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .launch_template import LaunchTemplate, LaunchTemplateDict


class ModifyLaunchTemplateResult(SdkBaseModel):
    launch_template: Optional[LaunchTemplate] = Field(default=UNSET, alias="LaunchTemplate")


class ModifyLaunchTemplateResultDict(TypedDict):
    launch_template: NotRequired[LaunchTemplateDict]
