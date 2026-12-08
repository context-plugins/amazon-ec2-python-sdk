from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .athena_integration import AthenaIntegration, AthenaIntegrationDict


class IntegrateServices(SdkBaseModel):
    athena_integrations: Optional[list[AthenaIntegration]] = Field(default=UNSET, alias="AthenaIntegrations")
    """Information about the integration with Amazon Athena."""


class IntegrateServicesDict(TypedDict):
    athena_integrations: NotRequired[list[AthenaIntegrationDict]]
