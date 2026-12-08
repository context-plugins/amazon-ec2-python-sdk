from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_specification import TagSpecification, TagSpecificationDict


class CreateIpamExternalResourceVerificationTokenRequest(SdkBaseModel):
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    ipam_id: str = Field(alias="IpamId")
    """The ID of the IPAM that will create the token."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """Token tags."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see Ensuring idempotency."""


class CreateIpamExternalResourceVerificationTokenRequestDict(TypedDict):
    dry_run: NotRequired[bool]
    ipam_id: str
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    client_token: NotRequired[str]
