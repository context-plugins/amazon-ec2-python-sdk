from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .create_verified_access_native_application_oidc_options import (
    CreateVerifiedAccessNativeApplicationOidcOptions,
    CreateVerifiedAccessNativeApplicationOidcOptionsDict,
)
from .create_verified_access_trust_provider_device_options import (
    CreateVerifiedAccessTrustProviderDeviceOptions,
    CreateVerifiedAccessTrustProviderDeviceOptionsDict,
)
from .create_verified_access_trust_provider_oidc_options import (
    CreateVerifiedAccessTrustProviderOidcOptions,
    CreateVerifiedAccessTrustProviderOidcOptionsDict,
)
from .enums.device_trust_provider_type_variant_qbnwoa import DeviceTrustProviderTypeVariantQbnwoaOrStr
from .enums.trust_provider_type_variant_rzojql import TrustProviderTypeVariantRzojqlOrStr
from .enums.user_trust_provider_type_variant_ubzhqm import UserTrustProviderTypeVariantUbzhqmOrStr
from .tag_specification import TagSpecification, TagSpecificationDict
from .verified_access_sse_specification_request import (
    VerifiedAccessSseSpecificationRequest,
    VerifiedAccessSseSpecificationRequestDict,
)


class ActionCreateVerifiedAccessTrustProviderRequest(SdkBaseModel):
    action: Literal["CreateVerifiedAccessTrustProvider"] = Field(
        default="CreateVerifiedAccessTrustProvider", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    trust_provider_type: TrustProviderTypeVariantRzojqlOrStr = Field(alias="TrustProviderType")
    """The type of trust provider."""

    user_trust_provider_type: Optional[UserTrustProviderTypeVariantUbzhqmOrStr] = Field(
        default=UNSET, alias="UserTrustProviderType"
    )
    """The type of user-based trust provider. This parameter is required when the provider type is user."""

    device_trust_provider_type: Optional[DeviceTrustProviderTypeVariantQbnwoaOrStr] = Field(
        default=UNSET, alias="DeviceTrustProviderType"
    )
    """The type of device-based trust provider. This parameter is required when the provider type is device."""

    oidc_options: Optional[CreateVerifiedAccessTrustProviderOidcOptions] = Field(default=UNSET, alias="OidcOptions")
    device_options: Optional[CreateVerifiedAccessTrustProviderDeviceOptions] = Field(
        default=UNSET, alias="DeviceOptions"
    )
    policy_reference_name: str = Field(alias="PolicyReferenceName")
    """The identifier to be used when working with policy rules."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the Verified Access trust provider."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to assign to the Verified Access trust provider."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive token that you provide to ensure idempotency of your modification request. For more
    information, see Ensuring idempotency."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    sse_specification: Optional[VerifiedAccessSseSpecificationRequest] = Field(default=UNSET, alias="SseSpecification")
    native_application_oidc_options: Optional[CreateVerifiedAccessNativeApplicationOidcOptions] = Field(
        default=UNSET, alias="NativeApplicationOidcOptions"
    )


class ActionCreateVerifiedAccessTrustProviderRequestDict(TypedDict):
    action: Literal["CreateVerifiedAccessTrustProvider"]
    version: Literal["2016-11-15"]
    trust_provider_type: TrustProviderTypeVariantRzojqlOrStr
    user_trust_provider_type: NotRequired[UserTrustProviderTypeVariantUbzhqmOrStr]
    device_trust_provider_type: NotRequired[DeviceTrustProviderTypeVariantQbnwoaOrStr]
    oidc_options: NotRequired[CreateVerifiedAccessTrustProviderOidcOptionsDict]
    device_options: NotRequired[CreateVerifiedAccessTrustProviderDeviceOptionsDict]
    policy_reference_name: str
    description: NotRequired[str]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    client_token: NotRequired[str]
    dry_run: NotRequired[bool]
    sse_specification: NotRequired[VerifiedAccessSseSpecificationRequestDict]
    native_application_oidc_options: NotRequired[CreateVerifiedAccessNativeApplicationOidcOptionsDict]
