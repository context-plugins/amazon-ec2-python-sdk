from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_connect_endpoint_dns_names import InstanceConnectEndpointDnsNames, InstanceConnectEndpointDnsNamesDict


class InstanceConnectEndpointPublicDnsNames(SdkBaseModel):
    ipv4: Optional[InstanceConnectEndpointDnsNames] = Field(default=UNSET, alias="Ipv4")
    dualstack: Optional[InstanceConnectEndpointDnsNames] = Field(default=UNSET, alias="Dualstack")


class InstanceConnectEndpointPublicDnsNamesDict(TypedDict):
    ipv4: NotRequired[InstanceConnectEndpointDnsNamesDict]
    dualstack: NotRequired[InstanceConnectEndpointDnsNamesDict]
