from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InstanceConnectEndpointDnsNames(SdkBaseModel):
    dns_name: Optional[str] = Field(default=UNSET, alias="DnsName")
    """The DNS name of the EC2 Instance Connect Endpoint."""

    fips_dns_name: Optional[str] = Field(default=UNSET, alias="FipsDnsName")
    """The Federal Information Processing Standards (FIPS) compliant DNS name of the EC2 Instance Connect Endpoint."""


class InstanceConnectEndpointDnsNamesDict(TypedDict):
    dns_name: NotRequired[str]
    fips_dns_name: NotRequired[str]
