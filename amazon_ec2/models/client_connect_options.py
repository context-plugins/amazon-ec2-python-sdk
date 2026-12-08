from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ClientConnectOptions(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """Indicates whether client connect options are enabled. The default is false (not enabled)."""

    lambda_function_arn: Optional[str] = Field(default=UNSET, alias="LambdaFunctionArn")
    """The Amazon Resource Name (ARN) of the Lambda function used for connection authorization."""


class ClientConnectOptionsDict(TypedDict):
    enabled: NotRequired[bool]
    lambda_function_arn: NotRequired[str]
