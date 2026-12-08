from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .client_vpn_endpoint_attribute_status import ClientVpnEndpointAttributeStatus, ClientVpnEndpointAttributeStatusDict


class ClientConnectResponseOptions(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """Indicates whether client connect options are enabled."""

    lambda_function_arn: Optional[str] = Field(default=UNSET, alias="LambdaFunctionArn")
    """The Amazon Resource Name (ARN) of the Lambda function used for connection authorization."""

    status: Optional[ClientVpnEndpointAttributeStatus] = Field(default=UNSET, alias="Status")


class ClientConnectResponseOptionsDict(TypedDict):
    enabled: NotRequired[bool]
    lambda_function_arn: NotRequired[str]
    status: NotRequired[ClientVpnEndpointAttributeStatusDict]
