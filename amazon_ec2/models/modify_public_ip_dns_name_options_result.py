from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ModifyPublicIpDnsNameOptionsResult(SdkBaseModel):
    successful: Optional[bool] = Field(default=UNSET, alias="Successful")
    """Whether or not the request was successful."""


class ModifyPublicIpDnsNameOptionsResultDict(TypedDict):
    successful: NotRequired[bool]
