from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.http_endpoint_instance_metadata_options_response import HttpEndpointInstanceMetadataOptionsResponseOrStr
from .enums.http_protocol_ipv6_instance_metadata_options_response import (
    HttpProtocolIpv6InstanceMetadataOptionsResponseOrStr,
)
from .enums.http_tokens_instance_metadata_options_response import HttpTokensInstanceMetadataOptionsResponseOrStr
from .enums.instance_metadata_tags_instance_metadata_options_response import (
    InstanceMetadataTagsInstanceMetadataOptionsResponseOrStr,
)
from .enums.state_pending import StatePendingOrStr


class InstanceMetadataOptionsResponseAmazonElasticComputeCloudOperationsApi(SdkBaseModel):
    state: Optional[StatePendingOrStr] = Field(default=UNSET, alias="State")
    """The state of the metadata option changes. pending - The metadata options are being updated and the instance is
    not ready to process metadata traffic with the new selection. applied - The metadata options have been successfully
    applied on the instance."""

    http_tokens: Optional[HttpTokensInstanceMetadataOptionsResponseOrStr] = Field(default=UNSET, alias="HttpTokens")
    """Indicates whether IMDSv2 is required. optional - IMDSv2 is optional, which means that you can use either IMDSv2
    or IMDSv1. required - IMDSv2 is required, which means that IMDSv1 is disabled, and you must use IMDSv2."""

    http_put_response_hop_limit: Optional[int] = Field(default=UNSET, alias="HttpPutResponseHopLimit")
    """The maximum number of hops that the metadata token can travel. Possible values: Integers from 1 to 64"""

    http_endpoint: Optional[HttpEndpointInstanceMetadataOptionsResponseOrStr] = Field(
        default=UNSET, alias="HttpEndpoint"
    )
    """Indicates whether the HTTP metadata endpoint on your instances is enabled or disabled. If the value is disabled,
    you cannot access your instance metadata."""

    http_protocol_ipv6: Optional[HttpProtocolIpv6InstanceMetadataOptionsResponseOrStr] = Field(
        default=UNSET, alias="HttpProtocolIpv6"
    )
    """Indicates whether the IPv6 endpoint for the instance metadata service is enabled or disabled. Default:
    disabled"""

    instance_metadata_tags: Optional[InstanceMetadataTagsInstanceMetadataOptionsResponseOrStr] = Field(
        default=UNSET, alias="InstanceMetadataTags"
    )
    """Indicates whether access to instance tags from the instance metadata is enabled or disabled. For more
    information, see View tags for your EC2 instances using instance metadata."""


class InstanceMetadataOptionsResponseAmazonElasticComputeCloudOperationsApiDict(TypedDict):
    state: NotRequired[StatePendingOrStr]
    http_tokens: NotRequired[HttpTokensInstanceMetadataOptionsResponseOrStr]
    http_put_response_hop_limit: NotRequired[int]
    http_endpoint: NotRequired[HttpEndpointInstanceMetadataOptionsResponseOrStr]
    http_protocol_ipv6: NotRequired[HttpProtocolIpv6InstanceMetadataOptionsResponseOrStr]
    instance_metadata_tags: NotRequired[InstanceMetadataTagsInstanceMetadataOptionsResponseOrStr]
