from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_amazon_elastic_compute_cloud_ipam_scope_api import TypeAmazonElasticComputeCloudIpamScopeApiOrStr


class ExternalAuthorityConfiguration(SdkBaseModel):
    type_: Optional[TypeAmazonElasticComputeCloudIpamScopeApiOrStr] = Field(default=UNSET, alias="Type")
    """The type of external authority."""

    external_resource_identifier: Optional[str] = Field(default=UNSET, alias="ExternalResourceIdentifier")
    """The identifier for the external resource managing this scope. For Infoblox integrations, this is the Infoblox
    resource identifier in the format .identity.account..."""


class ExternalAuthorityConfigurationDict(TypedDict):
    type_: NotRequired[TypeAmazonElasticComputeCloudIpamScopeApiOrStr]
    external_resource_identifier: NotRequired[str]
