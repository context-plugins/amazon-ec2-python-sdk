from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .account_vpc_encryption_control_exclusions import (
    AccountVpcEncryptionControlExclusions,
    AccountVpcEncryptionControlExclusionsDict,
)
from .enums.managed_by_amazon_elastic_compute_cloud_operations_api import (
    ManagedByAmazonElasticComputeCloudOperationsApiOrStr,
)
from .enums.mode_amazon_elastic_compute_cloud_operations_api import ModeAmazonElasticComputeCloudOperationsApiOrStr
from .enums.state_amazon_elastic_compute_cloud_operations_api import StateAmazonElasticComputeCloudOperationsApiOrStr


class AccountVpcEncryptionControl(SdkBaseModel):
    state: Optional[StateAmazonElasticComputeCloudOperationsApiOrStr] = Field(default=UNSET, alias="State")
    """The current state of the account-level VPC Encryption Control configuration."""

    mode: Optional[ModeAmazonElasticComputeCloudOperationsApiOrStr] = Field(default=UNSET, alias="Mode")
    """The encryption mode for the account-level VPC Encryption Control configuration."""

    exclusions: Optional[AccountVpcEncryptionControlExclusions] = Field(default=UNSET, alias="Exclusions")
    managed_by: Optional[ManagedByAmazonElasticComputeCloudOperationsApiOrStr] = Field(default=UNSET, alias="ManagedBy")
    """The entity that manages the account-level VPC Encryption Control configuration."""

    last_update_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdateTimestamp")
    """The date and time when the account-level VPC Encryption Control configuration was last updated."""


class AccountVpcEncryptionControlDict(TypedDict):
    state: NotRequired[StateAmazonElasticComputeCloudOperationsApiOrStr]
    mode: NotRequired[ModeAmazonElasticComputeCloudOperationsApiOrStr]
    exclusions: NotRequired[AccountVpcEncryptionControlExclusionsDict]
    managed_by: NotRequired[ManagedByAmazonElasticComputeCloudOperationsApiOrStr]
    last_update_timestamp: NotRequired[RFC3339DateTime]
