from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .new_dhcp_configuration import NewDhcpConfiguration, NewDhcpConfigurationDict
from .tag_specification import TagSpecification, TagSpecificationDict


class CreateDhcpOptionsRequest(SdkBaseModel):
    dhcp_configurations: list[NewDhcpConfiguration] = Field(alias="DhcpConfigurations")
    """A DHCP configuration option."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to assign to the DHCP option."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class CreateDhcpOptionsRequestDict(TypedDict):
    dhcp_configurations: list[NewDhcpConfigurationDict]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    dry_run: NotRequired[bool]
