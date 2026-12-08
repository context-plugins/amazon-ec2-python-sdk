from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PrivateDnsDetails(SdkBaseModel):
    private_dns_name: Optional[str] = Field(default=UNSET, alias="PrivateDnsName")
    """The private DNS name assigned to the VPC endpoint service."""


class PrivateDnsDetailsDict(TypedDict):
    private_dns_name: NotRequired[str]
