from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .verified_access_sse_specification_request import (
    VerifiedAccessSseSpecificationRequest,
    VerifiedAccessSseSpecificationRequestDict,
)


class ActionModifyVerifiedAccessEndpointPolicyRequest(SdkBaseModel):
    action: Literal["ModifyVerifiedAccessEndpointPolicy"] = Field(
        default="ModifyVerifiedAccessEndpointPolicy", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    verified_access_endpoint_id: str = Field(alias="VerifiedAccessEndpointId")
    """The ID of the Verified Access endpoint."""

    policy_enabled: Optional[bool] = Field(default=UNSET, alias="PolicyEnabled")
    """The status of the Verified Access policy."""

    policy_document: Optional[str] = Field(default=UNSET, alias="PolicyDocument")
    """The Verified Access policy document."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive token that you provide to ensure idempotency of your modification request. For more
    information, see Ensuring idempotency."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    sse_specification: Optional[VerifiedAccessSseSpecificationRequest] = Field(default=UNSET, alias="SseSpecification")


class ActionModifyVerifiedAccessEndpointPolicyRequestDict(TypedDict):
    action: Literal["ModifyVerifiedAccessEndpointPolicy"]
    version: Literal["2016-11-15"]
    verified_access_endpoint_id: str
    policy_enabled: NotRequired[bool]
    policy_document: NotRequired[str]
    client_token: NotRequired[str]
    dry_run: NotRequired[bool]
    sse_specification: NotRequired[VerifiedAccessSseSpecificationRequestDict]
