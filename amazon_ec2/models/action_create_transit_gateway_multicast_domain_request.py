from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .create_transit_gateway_multicast_domain_request_options import (
    CreateTransitGatewayMulticastDomainRequestOptions,
    CreateTransitGatewayMulticastDomainRequestOptionsDict,
)
from .tag_specification_amazon_elastic_compute_cloud_flow_log_api import (
    TagSpecificationAmazonElasticComputeCloudFlowLogApi,
    TagSpecificationAmazonElasticComputeCloudFlowLogApiDict,
)


class ActionCreateTransitGatewayMulticastDomainRequest(SdkBaseModel):
    action: Literal["CreateTransitGatewayMulticastDomain"] = Field(
        default="CreateTransitGatewayMulticastDomain", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    transit_gateway_id: str = Field(alias="TransitGatewayId")
    """The ID of the transit gateway."""

    options: Optional[CreateTransitGatewayMulticastDomainRequestOptions] = Field(default=UNSET, alias="Options")
    tag_specifications: Optional[list[TagSpecificationAmazonElasticComputeCloudFlowLogApi]] = Field(
        default=UNSET, alias="TagSpecifications"
    )
    """The tags for the transit gateway multicast domain."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionCreateTransitGatewayMulticastDomainRequestDict(TypedDict):
    action: Literal["CreateTransitGatewayMulticastDomain"]
    version: Literal["2016-11-15"]
    transit_gateway_id: str
    options: NotRequired[CreateTransitGatewayMulticastDomainRequestOptionsDict]
    tag_specifications: NotRequired[list[TagSpecificationAmazonElasticComputeCloudFlowLogApiDict]]
    dry_run: NotRequired[bool]
