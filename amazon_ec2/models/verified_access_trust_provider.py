from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .device_options import DeviceOptions, DeviceOptionsDict
from .enums.device_trust_provider_type import DeviceTrustProviderTypeOrStr
from .enums.trust_provider_type_amazon_elastic_compute_cloud_verified_access_trust_provider_api import (
    TrustProviderTypeAmazonElasticComputeCloudVerifiedAccessTrustProviderApiOrStr,
)
from .enums.user_trust_provider_type import UserTrustProviderTypeOrStr
from .native_application_oidc_options import NativeApplicationOidcOptions, NativeApplicationOidcOptionsDict
from .oidc_options import OidcOptions, OidcOptionsDict
from .tag_model import TagModel, TagModelDict
from .verified_access_sse_specification_response import (
    VerifiedAccessSseSpecificationResponse,
    VerifiedAccessSseSpecificationResponseDict,
)


class VerifiedAccessTrustProvider(SdkBaseModel):
    verified_access_trust_provider_id: Optional[str] = Field(default=UNSET, alias="VerifiedAccessTrustProviderId")
    """The ID of the Amazon Web Services Verified Access trust provider."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the Amazon Web Services Verified Access trust provider."""

    trust_provider_type: Optional[
        TrustProviderTypeAmazonElasticComputeCloudVerifiedAccessTrustProviderApiOrStr
    ] = Field(default=UNSET, alias="TrustProviderType")
    """The type of Verified Access trust provider."""

    user_trust_provider_type: Optional[UserTrustProviderTypeOrStr] = Field(default=UNSET, alias="UserTrustProviderType")
    """The type of user-based trust provider."""

    device_trust_provider_type: Optional[DeviceTrustProviderTypeOrStr] = Field(
        default=UNSET, alias="DeviceTrustProviderType"
    )
    """The type of device-based trust provider."""

    oidc_options: Optional[OidcOptions] = Field(default=UNSET, alias="OidcOptions")
    device_options: Optional[DeviceOptions] = Field(default=UNSET, alias="DeviceOptions")
    policy_reference_name: Optional[str] = Field(default=UNSET, alias="PolicyReferenceName")
    """The identifier to be used when working with policy rules."""

    creation_time: Optional[str] = Field(default=UNSET, alias="CreationTime")
    """The creation time."""

    last_updated_time: Optional[str] = Field(default=UNSET, alias="LastUpdatedTime")
    """The last updated time."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags."""

    sse_specification: Optional[VerifiedAccessSseSpecificationResponse] = Field(default=UNSET, alias="SseSpecification")
    native_application_oidc_options: Optional[NativeApplicationOidcOptions] = Field(
        default=UNSET, alias="NativeApplicationOidcOptions"
    )


class VerifiedAccessTrustProviderDict(TypedDict):
    verified_access_trust_provider_id: NotRequired[str]
    description: NotRequired[str]
    trust_provider_type: NotRequired[TrustProviderTypeAmazonElasticComputeCloudVerifiedAccessTrustProviderApiOrStr]
    user_trust_provider_type: NotRequired[UserTrustProviderTypeOrStr]
    device_trust_provider_type: NotRequired[DeviceTrustProviderTypeOrStr]
    oidc_options: NotRequired[OidcOptionsDict]
    device_options: NotRequired[DeviceOptionsDict]
    policy_reference_name: NotRequired[str]
    creation_time: NotRequired[str]
    last_updated_time: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    sse_specification: NotRequired[VerifiedAccessSseSpecificationResponseDict]
    native_application_oidc_options: NotRequired[NativeApplicationOidcOptionsDict]
