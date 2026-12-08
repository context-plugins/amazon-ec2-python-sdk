from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ec2_instance_connect_endpoint import Ec2InstanceConnectEndpoint, Ec2InstanceConnectEndpointDict


class DeleteInstanceConnectEndpointResult(SdkBaseModel):
    instance_connect_endpoint: Optional[Ec2InstanceConnectEndpoint] = Field(
        default=UNSET, alias="InstanceConnectEndpoint"
    )


class DeleteInstanceConnectEndpointResultDict(TypedDict):
    instance_connect_endpoint: NotRequired[Ec2InstanceConnectEndpointDict]
