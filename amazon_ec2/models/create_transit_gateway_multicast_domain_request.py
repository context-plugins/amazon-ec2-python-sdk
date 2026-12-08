from __future__ import annotations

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


class CreateTransitGatewayMulticastDomainRequest(SdkBaseModel):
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


class CreateTransitGatewayMulticastDomainRequestDict(TypedDict):
    transit_gateway_id: str
    options: NotRequired[CreateTransitGatewayMulticastDomainRequestOptionsDict]
    tag_specifications: NotRequired[list[TagSpecificationAmazonElasticComputeCloudFlowLogApiDict]]
    dry_run: NotRequired[bool]
