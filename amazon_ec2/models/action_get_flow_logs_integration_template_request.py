from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .integrate_services import IntegrateServices, IntegrateServicesDict


class ActionGetFlowLogsIntegrationTemplateRequest(SdkBaseModel):
    action: Literal["GetFlowLogsIntegrationTemplate"] = Field(default="GetFlowLogsIntegrationTemplate", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    flow_log_id: str = Field(alias="FlowLogId")
    """The ID of the flow log."""

    config_delivery_s3_destination_arn: str = Field(alias="ConfigDeliveryS3DestinationArn")
    """To store the CloudFormation template in Amazon S3, specify the location in Amazon S3."""

    integrate_services: IntegrateServices = Field(alias="IntegrateServices")


class ActionGetFlowLogsIntegrationTemplateRequestDict(TypedDict):
    action: Literal["GetFlowLogsIntegrationTemplate"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    flow_log_id: str
    config_delivery_s3_destination_arn: str
    integrate_services: IntegrateServicesDict
