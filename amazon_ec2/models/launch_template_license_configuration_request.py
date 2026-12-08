from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LaunchTemplateLicenseConfigurationRequest(SdkBaseModel):
    license_configuration_arn: Optional[str] = Field(default=UNSET, alias="LicenseConfigurationArn")
    """The Amazon Resource Name (ARN) of the license configuration."""


class LaunchTemplateLicenseConfigurationRequestDict(TypedDict):
    license_configuration_arn: NotRequired[str]
