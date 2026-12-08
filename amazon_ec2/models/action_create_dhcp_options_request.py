from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .new_dhcp_configuration import NewDhcpConfiguration, NewDhcpConfigurationDict
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateDhcpOptionsRequest(SdkBaseModel):
    action: Literal["CreateDhcpOptions"] = Field(default="CreateDhcpOptions", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dhcp_configurations: list[NewDhcpConfiguration] = Field(alias="DhcpConfigurations")
    """A DHCP configuration option."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to assign to the DHCP option."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionCreateDhcpOptionsRequestDict(TypedDict):
    action: Literal["CreateDhcpOptions"]
    version: Literal["2016-11-15"]
    dhcp_configurations: list[NewDhcpConfigurationDict]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    dry_run: NotRequired[bool]
