from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.http_endpoint_instance_metadata_options_request import HttpEndpointInstanceMetadataOptionsRequestOrStr
from .enums.http_protocol_ipv6_instance_metadata_options_request import (
    HttpProtocolIpv6InstanceMetadataOptionsRequestOrStr,
)
from .enums.http_tokens_instance_metadata_options_request import HttpTokensInstanceMetadataOptionsRequestOrStr
from .enums.instance_metadata_tags_instance_metadata_options_request import (
    InstanceMetadataTagsInstanceMetadataOptionsRequestOrStr,
)


class InstanceMetadataOptionsRequest(SdkBaseModel):
    http_tokens: Optional[HttpTokensInstanceMetadataOptionsRequestOrStr] = Field(default=UNSET, alias="HttpTokens")
    """Indicates whether IMDSv2 is required. optional - IMDSv2 is optional, which means that you can use either IMDSv2
    or IMDSv1. required - IMDSv2 is required, which means that IMDSv1 is disabled, and you must use IMDSv2. Default: If
    the value of ImdsSupport for the Amazon Machine Image (AMI) for your instance is v2.0 and the account level default
    is set to no-preference, the default is required. If the value of ImdsSupport for the Amazon Machine Image (AMI) for
    your instance is v2.0, but the account level default is set to V1 or V2, the default is optional. The default value
    can also be affected by"""

    http_put_response_hop_limit: Optional[int] = Field(default=UNSET, alias="HttpPutResponseHopLimit")
    """The maximum number of hops that the metadata token can travel. Possible values: Integers from 1 to 64"""

    http_endpoint: Optional[HttpEndpointInstanceMetadataOptionsRequestOrStr] = Field(
        default=UNSET, alias="HttpEndpoint"
    )
    """Enables or disables the HTTP metadata endpoint on your instances. If you specify a value of disabled, you cannot
    access your instance metadata. Default: enabled"""

    http_protocol_ipv6: Optional[HttpProtocolIpv6InstanceMetadataOptionsRequestOrStr] = Field(
        default=UNSET, alias="HttpProtocolIpv6"
    )
    """Enables or disables the IPv6 endpoint for the instance metadata service. Default: disabled"""

    instance_metadata_tags: Optional[InstanceMetadataTagsInstanceMetadataOptionsRequestOrStr] = Field(
        default=UNSET, alias="InstanceMetadataTags"
    )
    """Set to enabled to allow access to instance tags from the instance metadata. Set to disabled to turn off access to
    instance tags from the instance metadata. For more information, see View tags for your EC2 instances using instance
    metadata. Default: disabled"""


class InstanceMetadataOptionsRequestDict(TypedDict):
    http_tokens: NotRequired[HttpTokensInstanceMetadataOptionsRequestOrStr]
    http_put_response_hop_limit: NotRequired[int]
    http_endpoint: NotRequired[HttpEndpointInstanceMetadataOptionsRequestOrStr]
    http_protocol_ipv6: NotRequired[HttpProtocolIpv6InstanceMetadataOptionsRequestOrStr]
    instance_metadata_tags: NotRequired[InstanceMetadataTagsInstanceMetadataOptionsRequestOrStr]
