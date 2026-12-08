from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.http_endpoint_nopreference import HttpEndpointNopreferenceOrStr
from .enums.http_tokens_enforced_nopreference import HttpTokensEnforcedNopreferenceOrStr
from .enums.http_tokens_nopreference import HttpTokensNopreferenceOrStr
from .enums.instance_metadata_tags_nopreference import InstanceMetadataTagsNopreferenceOrStr


class ActionModifyInstanceMetadataDefaultsRequest(SdkBaseModel):
    action: Literal["ModifyInstanceMetadataDefaults"] = Field(default="ModifyInstanceMetadataDefaults", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    http_tokens: Optional[HttpTokensNopreferenceOrStr] = Field(default=UNSET, alias="HttpTokens")
    """Indicates whether IMDSv2 is required. optional – IMDSv2 is optional, which means that you can use either IMDSv2
    or IMDSv1. required – IMDSv2 is required, which means that IMDSv1 is disabled, and you must use IMDSv2."""

    http_put_response_hop_limit: Optional[int] = Field(default=UNSET, alias="HttpPutResponseHopLimit")
    """The maximum number of hops that the metadata token can travel. To indicate no preference, specify -1. Possible
    values: Integers from 1 to 64, and -1 to indicate no preference"""

    http_endpoint: Optional[HttpEndpointNopreferenceOrStr] = Field(default=UNSET, alias="HttpEndpoint")
    """Enables or disables the IMDS endpoint on an instance. When disabled, the instance metadata can't be accessed."""

    instance_metadata_tags: Optional[InstanceMetadataTagsNopreferenceOrStr] = Field(
        default=UNSET, alias="InstanceMetadataTags"
    )
    """Enables or disables access to an instance's tags from the instance metadata. For more information, see View tags
    for your EC2 instances using instance metadata in the Amazon EC2 User Guide."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the operation, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    http_tokens_enforced: Optional[HttpTokensEnforcedNopreferenceOrStr] = Field(
        default=UNSET, alias="HttpTokensEnforced"
    )
    """Specifies whether to enforce the requirement of IMDSv2 on an instance at the time of launch. When enforcement is
    enabled, the instance can't launch unless IMDSv2 (HttpTokens) is set to required. For more information, see Enforce
    IMDSv2 at the account level in the Amazon EC2 User Guide."""


class ActionModifyInstanceMetadataDefaultsRequestDict(TypedDict):
    action: Literal["ModifyInstanceMetadataDefaults"]
    version: Literal["2016-11-15"]
    http_tokens: NotRequired[HttpTokensNopreferenceOrStr]
    http_put_response_hop_limit: NotRequired[int]
    http_endpoint: NotRequired[HttpEndpointNopreferenceOrStr]
    instance_metadata_tags: NotRequired[InstanceMetadataTagsNopreferenceOrStr]
    dry_run: NotRequired[bool]
    http_tokens_enforced: NotRequired[HttpTokensEnforcedNopreferenceOrStr]
