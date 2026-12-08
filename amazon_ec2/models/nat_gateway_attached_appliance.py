from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.attachment_state import AttachmentStateOrStr
from .enums.modification_state import ModificationStateOrStr
from .enums.type_amazon_elastic_compute_cloud_nat_gateway_api import TypeAmazonElasticComputeCloudNatGatewayApiOrStr


class NatGatewayAttachedAppliance(SdkBaseModel):
    type_: Optional[TypeAmazonElasticComputeCloudNatGatewayApiOrStr] = Field(default=UNSET, alias="Type")
    """The type of appliance attached to the NAT Gateway. For network firewall proxy functionality, this will be
    "network-firewall-proxy"."""

    appliance_arn: Optional[str] = Field(default=UNSET, alias="ApplianceArn")
    """The Amazon Resource Name (ARN) of the attached appliance, identifying the specific proxy or security appliance
    resource."""

    vpc_endpoint_id: Optional[str] = Field(default=UNSET, alias="VpcEndpointId")
    """The VPC endpoint ID used to route traffic from application VPCs to the proxy for inspection and filtering."""

    attachment_state: Optional[AttachmentStateOrStr] = Field(default=UNSET, alias="AttachmentState")
    """The current attachment state of the appliance."""

    modification_state: Optional[ModificationStateOrStr] = Field(default=UNSET, alias="ModificationState")
    """The current modification state of the appliance."""

    failure_code: Optional[str] = Field(default=UNSET, alias="FailureCode")
    """The failure code if the appliance attachment or modification operation failed."""

    failure_message: Optional[str] = Field(default=UNSET, alias="FailureMessage")
    """A descriptive message explaining the failure if the appliance attachment or modification operation failed."""


class NatGatewayAttachedApplianceDict(TypedDict):
    type_: NotRequired[TypeAmazonElasticComputeCloudNatGatewayApiOrStr]
    appliance_arn: NotRequired[str]
    vpc_endpoint_id: NotRequired[str]
    attachment_state: NotRequired[AttachmentStateOrStr]
    modification_state: NotRequired[ModificationStateOrStr]
    failure_code: NotRequired[str]
    failure_message: NotRequired[str]
