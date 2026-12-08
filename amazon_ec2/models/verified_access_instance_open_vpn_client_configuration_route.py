from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VerifiedAccessInstanceOpenVpnClientConfigurationRoute(SdkBaseModel):
    cidr: Optional[str] = Field(default=UNSET, alias="Cidr")
    """The CIDR block."""


class VerifiedAccessInstanceOpenVpnClientConfigurationRouteDict(TypedDict):
    cidr: NotRequired[str]
