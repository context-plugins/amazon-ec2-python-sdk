from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ec2_instance_connect_endpoint import Ec2InstanceConnectEndpoint, Ec2InstanceConnectEndpointDict


class CreateInstanceConnectEndpointResult(SdkBaseModel):
    instance_connect_endpoint: Optional[Ec2InstanceConnectEndpoint] = Field(
        default=UNSET, alias="InstanceConnectEndpoint"
    )
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive idempotency token provided by the client in the the request."""


class CreateInstanceConnectEndpointResultDict(TypedDict):
    instance_connect_endpoint: NotRequired[Ec2InstanceConnectEndpointDict]
    client_token: NotRequired[str]
