from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class IpamInternetRegistryAssociationCidr(SdkBaseModel):
    cidr: Optional[str] = Field(default=UNSET, alias="Cidr")
    """The IP address prefix in CIDR notation."""

    last_observed_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastObservedAt")
    """The time when the CIDR was last observed at the internet registry."""


class IpamInternetRegistryAssociationCidrDict(TypedDict):
    cidr: NotRequired[str]
    last_observed_at: NotRequired[RFC3339DateTime]
