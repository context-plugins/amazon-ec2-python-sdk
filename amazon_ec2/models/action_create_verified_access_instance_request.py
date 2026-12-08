from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateVerifiedAccessInstanceRequest(SdkBaseModel):
    action: Literal["CreateVerifiedAccessInstance"] = Field(default="CreateVerifiedAccessInstance", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the Verified Access instance."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to assign to the Verified Access instance."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive token that you provide to ensure idempotency of your modification request. For more
    information, see Ensuring idempotency."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    fips_enabled: Optional[bool] = Field(default=UNSET, alias="FIPSEnabled")
    """Enable or disable support for Federal Information Processing Standards (FIPS) on the instance."""

    cidr_endpoints_custom_sub_domain: Optional[str] = Field(default=UNSET, alias="CidrEndpointsCustomSubDomain")
    """The custom subdomain."""


class ActionCreateVerifiedAccessInstanceRequestDict(TypedDict):
    action: Literal["CreateVerifiedAccessInstance"]
    version: Literal["2016-11-15"]
    description: NotRequired[str]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    client_token: NotRequired[str]
    dry_run: NotRequired[bool]
    fips_enabled: NotRequired[bool]
    cidr_endpoints_custom_sub_domain: NotRequired[str]
