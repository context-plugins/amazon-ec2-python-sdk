from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.provisioning_status import ProvisioningStatusOrStr


class ActiveVpnTunnelStatus(SdkBaseModel):
    phase1_encryption_algorithm: Optional[str] = Field(default=UNSET, alias="Phase1EncryptionAlgorithm")
    """The encryption algorithm negotiated in Phase 1 IKE negotiations."""

    phase2_encryption_algorithm: Optional[str] = Field(default=UNSET, alias="Phase2EncryptionAlgorithm")
    """The encryption algorithm negotiated in Phase 2 IKE negotiations."""

    phase1_integrity_algorithm: Optional[str] = Field(default=UNSET, alias="Phase1IntegrityAlgorithm")
    """The integrity algorithm negotiated in Phase 1 IKE negotiations."""

    phase2_integrity_algorithm: Optional[str] = Field(default=UNSET, alias="Phase2IntegrityAlgorithm")
    """The integrity algorithm negotiated in Phase 2 IKE negotiations."""

    phase1_dh_group: Optional[int] = Field(default=UNSET, alias="Phase1DHGroup")
    """The Diffie-Hellman group number being used in Phase 1 IKE negotiations."""

    phase2_dh_group: Optional[int] = Field(default=UNSET, alias="Phase2DHGroup")
    """The Diffie-Hellman group number being used in Phase 2 IKE negotiations."""

    ike_version: Optional[str] = Field(default=UNSET, alias="IkeVersion")
    """The version of the Internet Key Exchange (IKE) protocol being used."""

    provisioning_status: Optional[ProvisioningStatusOrStr] = Field(default=UNSET, alias="ProvisioningStatus")
    """The current provisioning status of the VPN tunnel."""

    provisioning_status_reason: Optional[str] = Field(default=UNSET, alias="ProvisioningStatusReason")
    """The reason for the current provisioning status."""


class ActiveVpnTunnelStatusDict(TypedDict):
    phase1_encryption_algorithm: NotRequired[str]
    phase2_encryption_algorithm: NotRequired[str]
    phase1_integrity_algorithm: NotRequired[str]
    phase2_integrity_algorithm: NotRequired[str]
    phase1_dh_group: NotRequired[int]
    phase2_dh_group: NotRequired[int]
    ike_version: NotRequired[str]
    provisioning_status: NotRequired[ProvisioningStatusOrStr]
    provisioning_status_reason: NotRequired[str]
