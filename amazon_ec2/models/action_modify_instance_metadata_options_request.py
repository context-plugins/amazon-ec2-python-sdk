from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.http_endpoint_variant_vnhdgf import HttpEndpointVariantVnhdgfOrStr
from .enums.http_protocol_ipv6_variant_rrlnkx import HttpProtocolIpv6VariantRrlnkxOrStr
from .enums.http_tokens_variant_okwwhm import HttpTokensVariantOkwwhmOrStr
from .enums.instance_metadata_tags_variant_wrqkne import InstanceMetadataTagsVariantWrqkneOrStr


class ActionModifyInstanceMetadataOptionsRequest(SdkBaseModel):
    action: Literal["ModifyInstanceMetadataOptions"] = Field(default="ModifyInstanceMetadataOptions", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    instance_id: str = Field(alias="InstanceId")
    """The ID of the instance."""

    http_tokens: Optional[HttpTokensVariantOkwwhmOrStr] = Field(default=UNSET, alias="HttpTokens")
    """Indicates whether IMDSv2 is required. optional - IMDSv2 is optional. You can choose whether to send a session
    token in your instance metadata retrieval requests. If you retrieve IAM role credentials without a session token,
    you receive the IMDSv1 role credentials. If you retrieve IAM role credentials using a valid session token, you
    receive the IMDSv2 role credentials. required - IMDSv2 is required. You must send a session token in your instance
    metadata retrieval requests. With this option, retrieving the IAM role credentials always returns IMDSv2
    credentials; IMDSv1 credentials are not avail"""

    http_put_response_hop_limit: Optional[int] = Field(default=UNSET, alias="HttpPutResponseHopLimit")
    """The desired HTTP PUT response hop limit for instance metadata requests. The larger the number, the further
    instance metadata requests can travel. If no parameter is specified, the existing state is maintained. Possible
    values: Integers from 1 to 64"""

    http_endpoint: Optional[HttpEndpointVariantVnhdgfOrStr] = Field(default=UNSET, alias="HttpEndpoint")
    """Enables or disables the HTTP metadata endpoint on your instances. If this parameter is not specified, the
    existing state is maintained. If you specify a value of disabled, you cannot access your instance metadata."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    http_protocol_ipv6: Optional[HttpProtocolIpv6VariantRrlnkxOrStr] = Field(default=UNSET, alias="HttpProtocolIpv6")
    """Enables or disables the IPv6 endpoint for the instance metadata service. Applies only if you enabled the HTTP
    metadata endpoint."""

    instance_metadata_tags: Optional[InstanceMetadataTagsVariantWrqkneOrStr] = Field(
        default=UNSET, alias="InstanceMetadataTags"
    )
    """Set to enabled to allow access to instance tags from the instance metadata. Set to disabled to turn off access to
    instance tags from the instance metadata. For more information, see View tags for your EC2 instances using instance
    metadata."""


class ActionModifyInstanceMetadataOptionsRequestDict(TypedDict):
    action: Literal["ModifyInstanceMetadataOptions"]
    version: Literal["2016-11-15"]
    instance_id: str
    http_tokens: NotRequired[HttpTokensVariantOkwwhmOrStr]
    http_put_response_hop_limit: NotRequired[int]
    http_endpoint: NotRequired[HttpEndpointVariantVnhdgfOrStr]
    dry_run: NotRequired[bool]
    http_protocol_ipv6: NotRequired[HttpProtocolIpv6VariantRrlnkxOrStr]
    instance_metadata_tags: NotRequired[InstanceMetadataTagsVariantWrqkneOrStr]
