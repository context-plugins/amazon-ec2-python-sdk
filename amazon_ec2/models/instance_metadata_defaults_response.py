from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.http_endpoint_amazon_elastic_compute_cloud_operations_api import (
    HttpEndpointAmazonElasticComputeCloudOperationsApiOrStr,
)
from .enums.http_tokens_amazon_elastic_compute_cloud_operations_api import (
    HttpTokensAmazonElasticComputeCloudOperationsApiOrStr,
)
from .enums.http_tokens_enforced import HttpTokensEnforcedOrStr
from .enums.instance_metadata_tags_amazon_elastic_compute_cloud_operations_api import (
    InstanceMetadataTagsAmazonElasticComputeCloudOperationsApiOrStr,
)
from .enums.managed_by_instance_metadata_defaults_response import ManagedByInstanceMetadataDefaultsResponseOrStr


class InstanceMetadataDefaultsResponse(SdkBaseModel):
    http_tokens: Optional[HttpTokensAmazonElasticComputeCloudOperationsApiOrStr] = Field(
        default=UNSET, alias="HttpTokens"
    )
    """Indicates whether IMDSv2 is required. optional – IMDSv2 is optional, which means that you can use either IMDSv2
    or IMDSv1. required – IMDSv2 is required, which means that IMDSv1 is disabled, and you must use IMDSv2."""

    http_put_response_hop_limit: Optional[int] = Field(default=UNSET, alias="HttpPutResponseHopLimit")
    """The maximum number of hops that the metadata token can travel."""

    http_endpoint: Optional[HttpEndpointAmazonElasticComputeCloudOperationsApiOrStr] = Field(
        default=UNSET, alias="HttpEndpoint"
    )
    """Indicates whether the IMDS endpoint for an instance is enabled or disabled. When disabled, the instance metadata
    can't be accessed."""

    instance_metadata_tags: Optional[InstanceMetadataTagsAmazonElasticComputeCloudOperationsApiOrStr] = Field(
        default=UNSET, alias="InstanceMetadataTags"
    )
    """Indicates whether access to instance tags from the instance metadata is enabled or disabled. For more
    information, see View tags for your EC2 instances using instance metadata in the Amazon EC2 User Guide."""

    managed_by: Optional[ManagedByInstanceMetadataDefaultsResponseOrStr] = Field(default=UNSET, alias="ManagedBy")
    """The entity that manages the IMDS default settings. Possible values include: account - The IMDS default settings
    are managed by the account. declarative-policy - The IMDS default settings are managed by a declarative policy and
    can't be modified by the account."""

    managed_exception_message: Optional[str] = Field(default=UNSET, alias="ManagedExceptionMessage")
    """The customized exception message that is specified in the declarative policy."""

    http_tokens_enforced: Optional[HttpTokensEnforcedOrStr] = Field(default=UNSET, alias="HttpTokensEnforced")
    """Indicates whether to enforce the requirement of IMDSv2 on an instance at the time of launch. When enforcement is
    enabled, the instance can't launch unless IMDSv2 (HttpTokens) is set to required."""


class InstanceMetadataDefaultsResponseDict(TypedDict):
    http_tokens: NotRequired[HttpTokensAmazonElasticComputeCloudOperationsApiOrStr]
    http_put_response_hop_limit: NotRequired[int]
    http_endpoint: NotRequired[HttpEndpointAmazonElasticComputeCloudOperationsApiOrStr]
    instance_metadata_tags: NotRequired[InstanceMetadataTagsAmazonElasticComputeCloudOperationsApiOrStr]
    managed_by: NotRequired[ManagedByInstanceMetadataDefaultsResponseOrStr]
    managed_exception_message: NotRequired[str]
    http_tokens_enforced: NotRequired[HttpTokensEnforcedOrStr]
