from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .launch_template_version import LaunchTemplateVersion, LaunchTemplateVersionDict
from .validation_warning import ValidationWarning, ValidationWarningDict


class CreateLaunchTemplateVersionResult(SdkBaseModel):
    launch_template_version: Optional[LaunchTemplateVersion] = Field(default=UNSET, alias="LaunchTemplateVersion")
    warning: Optional[ValidationWarning] = Field(default=UNSET, alias="Warning")


class CreateLaunchTemplateVersionResultDict(TypedDict):
    launch_template_version: NotRequired[LaunchTemplateVersionDict]
    warning: NotRequired[ValidationWarningDict]
