from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImportImageLicenseConfigurationResponse(SdkBaseModel):
    license_configuration_arn: Optional[str] = Field(default=UNSET, alias="LicenseConfigurationArn")
    """The ARN of a license configuration."""


class ImportImageLicenseConfigurationResponseDict(TypedDict):
    license_configuration_arn: NotRequired[str]
