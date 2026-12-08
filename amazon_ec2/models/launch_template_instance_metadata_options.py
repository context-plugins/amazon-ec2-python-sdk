from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.http_endpoint_amazon_elastic_compute_cloud_launch_template_version_api import (
    HttpEndpointAmazonElasticComputeCloudLaunchTemplateVersionApiOrStr,
)
from .enums.http_protocol_ipv6_instance_metadata_options_request import (
    HttpProtocolIpv6InstanceMetadataOptionsRequestOrStr,
)
from .enums.http_tokens_amazon_elastic_compute_cloud_launch_template_version_api import (
    HttpTokensAmazonElasticComputeCloudLaunchTemplateVersionApiOrStr,
)
from .enums.instance_metadata_tags_instance_metadata_options_request import (
    InstanceMetadataTagsInstanceMetadataOptionsRequestOrStr,
)
from .enums.state_instance_metadata_options_response import StateInstanceMetadataOptionsResponseOrStr


class LaunchTemplateInstanceMetadataOptions(SdkBaseModel):
    state: Optional[StateInstanceMetadataOptionsResponseOrStr] = Field(default=UNSET, alias="State")
    """The state of the metadata option changes. pending - The metadata options are being updated and the instance is
    not ready to process metadata traffic with the new selection. applied - The metadata options have been successfully
    applied on the instance."""

    http_tokens: Optional[HttpTokensAmazonElasticComputeCloudLaunchTemplateVersionApiOrStr] = Field(
        default=UNSET, alias="HttpTokens"
    )
    """Indicates whether IMDSv2 is required. optional - IMDSv2 is optional. You can choose whether to send a session
    token in your instance metadata retrieval requests. If you retrieve IAM role credentials without a session token,
    you receive the IMDSv1 role credentials. If you retrieve IAM role credentials using a valid session token, you
    receive the IMDSv2 role credentials. required - IMDSv2 is required. You must send a session token in your instance
    metadata retrieval requests. With this option, retrieving the IAM role credentials always returns IMDSv2
    credentials; IMDSv1 credentials are not avail"""

    http_put_response_hop_limit: Optional[int] = Field(default=UNSET, alias="HttpPutResponseHopLimit")
    """The desired HTTP PUT response hop limit for instance metadata requests. The larger the number, the further
    instance metadata requests can travel. Possible values: Integers from 1 to 64"""

    http_endpoint: Optional[HttpEndpointAmazonElasticComputeCloudLaunchTemplateVersionApiOrStr] = Field(
        default=UNSET, alias="HttpEndpoint"
    )
    """Enables or disables the HTTP metadata endpoint on your instances. If the parameter is not specified, the default
    state is enabled. If you specify a value of disabled, you will not be able to access your instance metadata."""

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


class LaunchTemplateInstanceMetadataOptionsDict(TypedDict):
    state: NotRequired[StateInstanceMetadataOptionsResponseOrStr]
    http_tokens: NotRequired[HttpTokensAmazonElasticComputeCloudLaunchTemplateVersionApiOrStr]
    http_put_response_hop_limit: NotRequired[int]
    http_endpoint: NotRequired[HttpEndpointAmazonElasticComputeCloudLaunchTemplateVersionApiOrStr]
    http_protocol_ipv6: NotRequired[HttpProtocolIpv6InstanceMetadataOptionsRequestOrStr]
    instance_metadata_tags: NotRequired[InstanceMetadataTagsInstanceMetadataOptionsRequestOrStr]
