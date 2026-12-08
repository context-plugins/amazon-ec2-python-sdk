from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_amazon_elastic_compute_cloud_vpc_endpoint_service_configuration_api import (
    StateAmazonElasticComputeCloudVpcEndpointServiceConfigurationApiOrStr,
)


class PrivateDnsNameConfiguration(SdkBaseModel):
    state: Optional[StateAmazonElasticComputeCloudVpcEndpointServiceConfigurationApiOrStr] = Field(
        default=UNSET, alias="State"
    )
    """The verification state of the VPC endpoint service. Consumers of the endpoint service can use the private name
    only when the state is verified."""

    type_: Optional[str] = Field(default=UNSET, alias="Type")
    """The endpoint service verification type, for example TXT."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The value the service provider adds to the private DNS name domain record before verification."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the record subdomain the service provider needs to create. The service provider adds the value text
    to the name."""


class PrivateDnsNameConfigurationDict(TypedDict):
    state: NotRequired[StateAmazonElasticComputeCloudVpcEndpointServiceConfigurationApiOrStr]
    type_: NotRequired[str]
    value: NotRequired[str]
    name: NotRequired[str]
