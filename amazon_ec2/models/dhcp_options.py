from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dhcp_configuration import DhcpConfiguration, DhcpConfigurationDict
from .tag_model import TagModel, TagModelDict


class DhcpOptions(SdkBaseModel):
    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The ID of the Amazon Web Services account that owns the DHCP options set."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Any tags assigned to the DHCP options set."""

    dhcp_options_id: Optional[str] = Field(default=UNSET, alias="DhcpOptionsId")
    """The ID of the set of DHCP options."""

    dhcp_configurations: Optional[list[DhcpConfiguration]] = Field(default=UNSET, alias="DhcpConfigurations")
    """The DHCP options in the set."""


class DhcpOptionsDict(TypedDict):
    owner_id: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    dhcp_options_id: NotRequired[str]
    dhcp_configurations: NotRequired[list[DhcpConfigurationDict]]
