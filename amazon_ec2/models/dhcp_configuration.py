from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_value import AttributeValue, AttributeValueDict


class DhcpConfiguration(SdkBaseModel):
    key: Optional[str] = Field(default=UNSET, alias="Key")
    """The name of a DHCP option."""

    values: Optional[list[AttributeValue]] = Field(default=UNSET, alias="Values")
    """The values for the DHCP option."""


class DhcpConfigurationDict(TypedDict):
    key: NotRequired[str]
    values: NotRequired[list[AttributeValueDict]]
