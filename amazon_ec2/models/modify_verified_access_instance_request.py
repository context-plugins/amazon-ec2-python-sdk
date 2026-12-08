from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ModifyVerifiedAccessInstanceRequest(SdkBaseModel):
    verified_access_instance_id: str = Field(alias="VerifiedAccessInstanceId")
    """The ID of the Verified Access instance."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the Verified Access instance."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive token that you provide to ensure idempotency of your modification request. For more
    information, see Ensuring idempotency."""

    cidr_endpoints_custom_sub_domain: Optional[str] = Field(default=UNSET, alias="CidrEndpointsCustomSubDomain")
    """The custom subdomain."""


class ModifyVerifiedAccessInstanceRequestDict(TypedDict):
    verified_access_instance_id: str
    description: NotRequired[str]
    dry_run: NotRequired[bool]
    client_token: NotRequired[str]
    cidr_endpoints_custom_sub_domain: NotRequired[str]
