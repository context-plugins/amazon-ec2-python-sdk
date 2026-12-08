from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .service_configuration import ServiceConfiguration, ServiceConfigurationDict


class CreateVpcEndpointServiceConfigurationResult(SdkBaseModel):
    service_configuration: Optional[ServiceConfiguration] = Field(default=UNSET, alias="ServiceConfiguration")
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request."""


class CreateVpcEndpointServiceConfigurationResultDict(TypedDict):
    service_configuration: NotRequired[ServiceConfigurationDict]
    client_token: NotRequired[str]
