from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EnableVpcClassicLinkDnsSupportRequest(SdkBaseModel):
    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The ID of the VPC."""


class EnableVpcClassicLinkDnsSupportRequestDict(TypedDict):
    vpc_id: NotRequired[str]
