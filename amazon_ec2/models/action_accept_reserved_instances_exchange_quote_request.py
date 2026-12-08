from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .target_configuration_request import TargetConfigurationRequest, TargetConfigurationRequestDict


class ActionAcceptReservedInstancesExchangeQuoteRequest(SdkBaseModel):
    action: Literal["AcceptReservedInstancesExchangeQuote"] = Field(
        default="AcceptReservedInstancesExchangeQuote", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    reserved_instance_ids: list[str] = Field(alias="ReservedInstanceIds")
    """The IDs of the Convertible Reserved Instances to exchange for another Convertible Reserved Instance of the same
    or higher value."""

    target_configurations: Optional[list[TargetConfigurationRequest]] = Field(
        default=UNSET, alias="TargetConfigurations"
    )
    """The configuration of the target Convertible Reserved Instance to exchange for your current Convertible Reserved
    Instances."""


class ActionAcceptReservedInstancesExchangeQuoteRequestDict(TypedDict):
    action: Literal["AcceptReservedInstancesExchangeQuote"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    reserved_instance_ids: list[str]
    target_configurations: NotRequired[list[TargetConfigurationRequestDict]]
