from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict
from .verified_access_instance_custom_sub_domain import (
    VerifiedAccessInstanceCustomSubDomain,
    VerifiedAccessInstanceCustomSubDomainDict,
)
from .verified_access_trust_provider_condensed import (
    VerifiedAccessTrustProviderCondensed,
    VerifiedAccessTrustProviderCondensedDict,
)


class VerifiedAccessInstance(SdkBaseModel):
    verified_access_instance_id: Optional[str] = Field(default=UNSET, alias="VerifiedAccessInstanceId")
    """The ID of the Amazon Web Services Verified Access instance."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the Amazon Web Services Verified Access instance."""

    verified_access_trust_providers: Optional[list[VerifiedAccessTrustProviderCondensed]] = Field(
        default=UNSET, alias="VerifiedAccessTrustProviders"
    )
    """The IDs of the Amazon Web Services Verified Access trust providers."""

    creation_time: Optional[str] = Field(default=UNSET, alias="CreationTime")
    """The creation time."""

    last_updated_time: Optional[str] = Field(default=UNSET, alias="LastUpdatedTime")
    """The last updated time."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags."""

    fips_enabled: Optional[bool] = Field(default=UNSET, alias="FipsEnabled")
    """Indicates whether support for Federal Information Processing Standards (FIPS) is enabled on the instance."""

    cidr_endpoints_custom_sub_domain: Optional[VerifiedAccessInstanceCustomSubDomain] = Field(
        default=UNSET, alias="CidrEndpointsCustomSubDomain"
    )


class VerifiedAccessInstanceDict(TypedDict):
    verified_access_instance_id: NotRequired[str]
    description: NotRequired[str]
    verified_access_trust_providers: NotRequired[list[VerifiedAccessTrustProviderCondensedDict]]
    creation_time: NotRequired[str]
    last_updated_time: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    fips_enabled: NotRequired[bool]
    cidr_endpoints_custom_sub_domain: NotRequired[VerifiedAccessInstanceCustomSubDomainDict]
