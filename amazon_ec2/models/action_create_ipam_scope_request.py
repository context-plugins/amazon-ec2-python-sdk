from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .external_authority_configuration import ExternalAuthorityConfiguration, ExternalAuthorityConfigurationDict
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateIpamScopeRequest(SdkBaseModel):
    action: Literal["CreateIpamScope"] = Field(default="CreateIpamScope", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    ipam_id: str = Field(alias="IpamId")
    """The ID of the IPAM for which you're creating this scope."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the scope you're creating."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value
    as the filter value. For example, to find all resources that have a tag with the key Owner and the value TeamA,
    specify tag:Owner for the filter name and TeamA for the filter value."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see Ensuring idempotency."""

    external_authority_configuration: Optional[ExternalAuthorityConfiguration] = Field(
        default=UNSET, alias="ExternalAuthorityConfiguration"
    )


class ActionCreateIpamScopeRequestDict(TypedDict):
    action: Literal["CreateIpamScope"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    ipam_id: str
    description: NotRequired[str]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    client_token: NotRequired[str]
    external_authority_configuration: NotRequired[ExternalAuthorityConfigurationDict]
