from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .launch_template import LaunchTemplate, LaunchTemplateDict
from .validation_warning import ValidationWarning, ValidationWarningDict


class CreateLaunchTemplateResult(SdkBaseModel):
    launch_template: Optional[LaunchTemplate] = Field(default=UNSET, alias="LaunchTemplate")
    warning: Optional[ValidationWarning] = Field(default=UNSET, alias="Warning")


class CreateLaunchTemplateResultDict(TypedDict):
    launch_template: NotRequired[LaunchTemplateDict]
    warning: NotRequired[ValidationWarningDict]
