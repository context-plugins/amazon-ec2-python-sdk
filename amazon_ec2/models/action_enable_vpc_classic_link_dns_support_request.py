from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionEnableVpcClassicLinkDnsSupportRequest(SdkBaseModel):
    action: Literal["EnableVpcClassicLinkDnsSupport"] = Field(default="EnableVpcClassicLinkDnsSupport", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The ID of the VPC."""


class ActionEnableVpcClassicLinkDnsSupportRequestDict(TypedDict):
    action: Literal["EnableVpcClassicLinkDnsSupport"]
    version: Literal["2016-11-15"]
    vpc_id: NotRequired[str]
