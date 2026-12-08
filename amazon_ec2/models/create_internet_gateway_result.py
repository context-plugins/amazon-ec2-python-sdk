from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .internet_gateway import InternetGateway, InternetGatewayDict


class CreateInternetGatewayResult(SdkBaseModel):
    internet_gateway: Optional[InternetGateway] = Field(default=UNSET, alias="InternetGateway")


class CreateInternetGatewayResultDict(TypedDict):
    internet_gateway: NotRequired[InternetGatewayDict]
