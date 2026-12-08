from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpc_endpoint import VpcEndpoint, VpcEndpointDict


class CreateVpcEndpointResult(SdkBaseModel):
    vpc_endpoint: Optional[VpcEndpoint] = Field(default=UNSET, alias="VpcEndpoint")
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request."""


class CreateVpcEndpointResultDict(TypedDict):
    vpc_endpoint: NotRequired[VpcEndpointDict]
    client_token: NotRequired[str]
