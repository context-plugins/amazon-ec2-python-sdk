from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.attribute_amazon_elastic_compute_cloud_network_interface_attribute_api import (
    AttributeAmazonElasticComputeCloudNetworkInterfaceAttributeApiOrStr,
)


class DescribeNetworkInterfaceAttributeRequest(SdkBaseModel):
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    network_interface_id: str = Field(alias="NetworkInterfaceId")
    """The ID of the network interface."""

    attribute: Optional[AttributeAmazonElasticComputeCloudNetworkInterfaceAttributeApiOrStr] = Field(
        default=UNSET, alias="Attribute"
    )
    """The attribute of the network interface. This parameter is required."""


class DescribeNetworkInterfaceAttributeRequestDict(TypedDict):
    dry_run: NotRequired[bool]
    network_interface_id: str
    attribute: NotRequired[AttributeAmazonElasticComputeCloudNetworkInterfaceAttributeApiOrStr]
