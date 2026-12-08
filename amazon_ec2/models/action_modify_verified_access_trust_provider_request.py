from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .modify_verified_access_native_application_oidc_options import (
    ModifyVerifiedAccessNativeApplicationOidcOptions,
    ModifyVerifiedAccessNativeApplicationOidcOptionsDict,
)
from .modify_verified_access_trust_provider_device_options import (
    ModifyVerifiedAccessTrustProviderDeviceOptions,
    ModifyVerifiedAccessTrustProviderDeviceOptionsDict,
)
from .modify_verified_access_trust_provider_oidc_options import (
    ModifyVerifiedAccessTrustProviderOidcOptions,
    ModifyVerifiedAccessTrustProviderOidcOptionsDict,
)
from .verified_access_sse_specification_request import (
    VerifiedAccessSseSpecificationRequest,
    VerifiedAccessSseSpecificationRequestDict,
)


class ActionModifyVerifiedAccessTrustProviderRequest(SdkBaseModel):
    action: Literal["ModifyVerifiedAccessTrustProvider"] = Field(
        default="ModifyVerifiedAccessTrustProvider", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    verified_access_trust_provider_id: str = Field(alias="VerifiedAccessTrustProviderId")
    """The ID of the Verified Access trust provider."""

    oidc_options: Optional[ModifyVerifiedAccessTrustProviderOidcOptions] = Field(default=UNSET, alias="OidcOptions")
    device_options: Optional[ModifyVerifiedAccessTrustProviderDeviceOptions] = Field(
        default=UNSET, alias="DeviceOptions"
    )
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the Verified Access trust provider."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive token that you provide to ensure idempotency of your modification request. For more
    information, see Ensuring idempotency."""

    sse_specification: Optional[VerifiedAccessSseSpecificationRequest] = Field(default=UNSET, alias="SseSpecification")
    native_application_oidc_options: Optional[ModifyVerifiedAccessNativeApplicationOidcOptions] = Field(
        default=UNSET, alias="NativeApplicationOidcOptions"
    )


class ActionModifyVerifiedAccessTrustProviderRequestDict(TypedDict):
    action: Literal["ModifyVerifiedAccessTrustProvider"]
    version: Literal["2016-11-15"]
    verified_access_trust_provider_id: str
    oidc_options: NotRequired[ModifyVerifiedAccessTrustProviderOidcOptionsDict]
    device_options: NotRequired[ModifyVerifiedAccessTrustProviderDeviceOptionsDict]
    description: NotRequired[str]
    dry_run: NotRequired[bool]
    client_token: NotRequired[str]
    sse_specification: NotRequired[VerifiedAccessSseSpecificationRequestDict]
    native_application_oidc_options: NotRequired[ModifyVerifiedAccessNativeApplicationOidcOptionsDict]
