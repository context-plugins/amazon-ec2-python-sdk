from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class IpamInternetRegistryAssociationAsn(SdkBaseModel):
    asn: Optional[str] = Field(default=UNSET, alias="Asn")
    """The Autonomous System Number."""

    last_observed_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastObservedAt")
    """The time when the ASN was last observed at the internet registry."""


class IpamInternetRegistryAssociationAsnDict(TypedDict):
    asn: NotRequired[str]
    last_observed_at: NotRequired[RFC3339DateTime]
