from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ClassicLinkDnsSupport(SdkBaseModel):
    classic_link_dns_supported: Optional[bool] = Field(default=UNSET, alias="ClassicLinkDnsSupported")
    """Indicates whether ClassicLink DNS support is enabled for the VPC."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The ID of the VPC."""


class ClassicLinkDnsSupportDict(TypedDict):
    classic_link_dns_supported: NotRequired[bool]
    vpc_id: NotRequired[str]
