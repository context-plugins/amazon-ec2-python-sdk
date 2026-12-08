from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    form_body,
    param,
    raw_error_response,
    unwrap,
)
from ..models.action_create_vpc_block_public_access_exclusion_request import (
    ActionCreateVpcBlockPublicAccessExclusionRequest,
    ActionCreateVpcBlockPublicAccessExclusionRequestDict,
)
from ..models.action_delete_vpc_block_public_access_exclusion_request import (
    ActionDeleteVpcBlockPublicAccessExclusionRequest,
    ActionDeleteVpcBlockPublicAccessExclusionRequestDict,
)
from ..models.action_describe_vpc_block_public_access_exclusions_request import (
    ActionDescribeVpcBlockPublicAccessExclusionsRequest,
    ActionDescribeVpcBlockPublicAccessExclusionsRequestDict,
)
from ..models.action_modify_vpc_block_public_access_exclusion_request import (
    ActionModifyVpcBlockPublicAccessExclusionRequest,
    ActionModifyVpcBlockPublicAccessExclusionRequestDict,
)
from ..server.server import Server


class VpcBlockPublicAccessExclusionApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = VpcBlockPublicAccessExclusionApiWithRawResponse(client, server, auth)

    def create_vpc_block_public_access_exclusion(
        self,
        body: ActionCreateVpcBlockPublicAccessExclusionRequest | ActionCreateVpcBlockPublicAccessExclusionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Create a VPC Block Public Access (BPA) exclusion. A VPC BPA exclusion is a mode that can be applied to a
        single VPC or subnet that exempts it from the account’s BPA mode and will allow bidirectional or egress-only
        access. You can create BPA exclusions for VPCs and subnets even when BPA is not enabled on the account to ensure
        that there is no traffic disruption to the exclusions when VPC BPA is turned on. To learn more about VPC BPA,
        see Block public access to VPCs and subnets in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_vpc_block_public_access_exclusion(body, request_options=request_options)
        )

    def delete_vpc_block_public_access_exclusion(
        self,
        body: ActionDeleteVpcBlockPublicAccessExclusionRequest | ActionDeleteVpcBlockPublicAccessExclusionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Delete a VPC Block Public Access (BPA) exclusion. A VPC BPA exclusion is a mode that can be applied to a
        single VPC or subnet that exempts it from the account’s BPA mode and will allow bidirectional or egress-only
        access. You can create BPA exclusions for VPCs and subnets even when BPA is not enabled on the account to ensure
        that there is no traffic disruption to the exclusions when VPC BPA is turned on. To learn more about VPC BPA,
        see Block public access to VPCs and subnets in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_vpc_block_public_access_exclusion(body, request_options=request_options)
        )

    def describe_vpc_block_public_access_exclusions(
        self,
        body: (
            ActionDescribeVpcBlockPublicAccessExclusionsRequest
            | ActionDescribeVpcBlockPublicAccessExclusionsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describe VPC Block Public Access (BPA) exclusions. A VPC BPA exclusion is a mode that can be applied to a
        single VPC or subnet that exempts it from the account’s BPA mode and will allow bidirectional or egress-only
        access. You can create BPA exclusions for VPCs and subnets even when BPA is not enabled on the account to ensure
        that there is no traffic disruption to the exclusions when VPC BPA is turned on. To learn more about VPC BPA,
        see Block public access to VPCs and subnets in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_vpc_block_public_access_exclusions(body, request_options=request_options)
        )

    def modify_vpc_block_public_access_exclusion(
        self,
        body: ActionModifyVpcBlockPublicAccessExclusionRequest | ActionModifyVpcBlockPublicAccessExclusionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modify VPC Block Public Access (BPA) exclusions. A VPC BPA exclusion is a mode that can be applied to a
        single VPC or subnet that exempts it from the account’s BPA mode and will allow bidirectional or egress-only
        access. You can create BPA exclusions for VPCs and subnets even when BPA is not enabled on the account to ensure
        that there is no traffic disruption to the exclusions when VPC BPA is turned on.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.modify_vpc_block_public_access_exclusion(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> VpcBlockPublicAccessExclusionApiWithRawResponse:
        return self._with_raw_response


class AsyncVpcBlockPublicAccessExclusionApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncVpcBlockPublicAccessExclusionApiWithRawResponse(client, server, auth)

    async def create_vpc_block_public_access_exclusion(
        self,
        body: ActionCreateVpcBlockPublicAccessExclusionRequest | ActionCreateVpcBlockPublicAccessExclusionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Create a VPC Block Public Access (BPA) exclusion. A VPC BPA exclusion is a mode that can be applied to a
        single VPC or subnet that exempts it from the account’s BPA mode and will allow bidirectional or egress-only
        access. You can create BPA exclusions for VPCs and subnets even when BPA is not enabled on the account to ensure
        that there is no traffic disruption to the exclusions when VPC BPA is turned on. To learn more about VPC BPA,
        see Block public access to VPCs and subnets in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_vpc_block_public_access_exclusion(
                body, request_options=request_options
            ),
        )

    async def delete_vpc_block_public_access_exclusion(
        self,
        body: ActionDeleteVpcBlockPublicAccessExclusionRequest | ActionDeleteVpcBlockPublicAccessExclusionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Delete a VPC Block Public Access (BPA) exclusion. A VPC BPA exclusion is a mode that can be applied to a
        single VPC or subnet that exempts it from the account’s BPA mode and will allow bidirectional or egress-only
        access. You can create BPA exclusions for VPCs and subnets even when BPA is not enabled on the account to ensure
        that there is no traffic disruption to the exclusions when VPC BPA is turned on. To learn more about VPC BPA,
        see Block public access to VPCs and subnets in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_vpc_block_public_access_exclusion(
                body, request_options=request_options
            ),
        )

    async def describe_vpc_block_public_access_exclusions(
        self,
        body: (
            ActionDescribeVpcBlockPublicAccessExclusionsRequest
            | ActionDescribeVpcBlockPublicAccessExclusionsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describe VPC Block Public Access (BPA) exclusions. A VPC BPA exclusion is a mode that can be applied to a
        single VPC or subnet that exempts it from the account’s BPA mode and will allow bidirectional or egress-only
        access. You can create BPA exclusions for VPCs and subnets even when BPA is not enabled on the account to ensure
        that there is no traffic disruption to the exclusions when VPC BPA is turned on. To learn more about VPC BPA,
        see Block public access to VPCs and subnets in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_vpc_block_public_access_exclusions(
                body, request_options=request_options
            ),
        )

    async def modify_vpc_block_public_access_exclusion(
        self,
        body: ActionModifyVpcBlockPublicAccessExclusionRequest | ActionModifyVpcBlockPublicAccessExclusionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modify VPC Block Public Access (BPA) exclusions. A VPC BPA exclusion is a mode that can be applied to a
        single VPC or subnet that exempts it from the account’s BPA mode and will allow bidirectional or egress-only
        access. You can create BPA exclusions for VPCs and subnets even when BPA is not enabled on the account to ensure
        that there is no traffic disruption to the exclusions when VPC BPA is turned on.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.modify_vpc_block_public_access_exclusion(
                body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncVpcBlockPublicAccessExclusionApiWithRawResponse:
        return self._with_raw_response


class VpcBlockPublicAccessExclusionApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_vpc_block_public_access_exclusion(
        self,
        body: ActionCreateVpcBlockPublicAccessExclusionRequest | ActionCreateVpcBlockPublicAccessExclusionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Create a VPC Block Public Access (BPA) exclusion. A VPC BPA exclusion is a mode that can be applied to a
        single VPC or subnet that exempts it from the account’s BPA mode and will allow bidirectional or egress-only
        access. You can create BPA exclusions for VPCs and subnets even when BPA is not enabled on the account to ensure
        that there is no traffic disruption to the exclusions when VPC BPA is turned on. To learn more about VPC BPA,
        see Block public access to VPCs and subnets in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateVpcBlockPublicAccessExclusion"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionCreateVpcBlockPublicAccessExclusionRequest
                        | ActionCreateVpcBlockPublicAccessExclusionRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_vpc_block_public_access_exclusion(
        self,
        body: ActionDeleteVpcBlockPublicAccessExclusionRequest | ActionDeleteVpcBlockPublicAccessExclusionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Delete a VPC Block Public Access (BPA) exclusion. A VPC BPA exclusion is a mode that can be applied to a
        single VPC or subnet that exempts it from the account’s BPA mode and will allow bidirectional or egress-only
        access. You can create BPA exclusions for VPCs and subnets even when BPA is not enabled on the account to ensure
        that there is no traffic disruption to the exclusions when VPC BPA is turned on. To learn more about VPC BPA,
        see Block public access to VPCs and subnets in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteVpcBlockPublicAccessExclusion"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDeleteVpcBlockPublicAccessExclusionRequest
                        | ActionDeleteVpcBlockPublicAccessExclusionRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_vpc_block_public_access_exclusions(
        self,
        body: (
            ActionDescribeVpcBlockPublicAccessExclusionsRequest
            | ActionDescribeVpcBlockPublicAccessExclusionsRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describe VPC Block Public Access (BPA) exclusions. A VPC BPA exclusion is a mode that can be applied to a
        single VPC or subnet that exempts it from the account’s BPA mode and will allow bidirectional or egress-only
        access. You can create BPA exclusions for VPCs and subnets even when BPA is not enabled on the account to ensure
        that there is no traffic disruption to the exclusions when VPC BPA is turned on. To learn more about VPC BPA,
        see Block public access to VPCs and subnets in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeVpcBlockPublicAccessExclusions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeVpcBlockPublicAccessExclusionsRequest
                        | ActionDescribeVpcBlockPublicAccessExclusionsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def modify_vpc_block_public_access_exclusion(
        self,
        body: ActionModifyVpcBlockPublicAccessExclusionRequest | ActionModifyVpcBlockPublicAccessExclusionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modify VPC Block Public Access (BPA) exclusions. A VPC BPA exclusion is a mode that can be applied to a
        single VPC or subnet that exempts it from the account’s BPA mode and will allow bidirectional or egress-only
        access. You can create BPA exclusions for VPCs and subnets even when BPA is not enabled on the account to ensure
        that there is no traffic disruption to the exclusions when VPC BPA is turned on.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyVpcBlockPublicAccessExclusion"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionModifyVpcBlockPublicAccessExclusionRequest
                        | ActionModifyVpcBlockPublicAccessExclusionRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncVpcBlockPublicAccessExclusionApiWithRawResponse(
    SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]
):
    async def create_vpc_block_public_access_exclusion(
        self,
        body: ActionCreateVpcBlockPublicAccessExclusionRequest | ActionCreateVpcBlockPublicAccessExclusionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Create a VPC Block Public Access (BPA) exclusion. A VPC BPA exclusion is a mode that can be applied to a
        single VPC or subnet that exempts it from the account’s BPA mode and will allow bidirectional or egress-only
        access. You can create BPA exclusions for VPCs and subnets even when BPA is not enabled on the account to ensure
        that there is no traffic disruption to the exclusions when VPC BPA is turned on. To learn more about VPC BPA,
        see Block public access to VPCs and subnets in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateVpcBlockPublicAccessExclusion"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionCreateVpcBlockPublicAccessExclusionRequest
                        | ActionCreateVpcBlockPublicAccessExclusionRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_vpc_block_public_access_exclusion(
        self,
        body: ActionDeleteVpcBlockPublicAccessExclusionRequest | ActionDeleteVpcBlockPublicAccessExclusionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Delete a VPC Block Public Access (BPA) exclusion. A VPC BPA exclusion is a mode that can be applied to a
        single VPC or subnet that exempts it from the account’s BPA mode and will allow bidirectional or egress-only
        access. You can create BPA exclusions for VPCs and subnets even when BPA is not enabled on the account to ensure
        that there is no traffic disruption to the exclusions when VPC BPA is turned on. To learn more about VPC BPA,
        see Block public access to VPCs and subnets in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteVpcBlockPublicAccessExclusion"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDeleteVpcBlockPublicAccessExclusionRequest
                        | ActionDeleteVpcBlockPublicAccessExclusionRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_vpc_block_public_access_exclusions(
        self,
        body: (
            ActionDescribeVpcBlockPublicAccessExclusionsRequest
            | ActionDescribeVpcBlockPublicAccessExclusionsRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describe VPC Block Public Access (BPA) exclusions. A VPC BPA exclusion is a mode that can be applied to a
        single VPC or subnet that exempts it from the account’s BPA mode and will allow bidirectional or egress-only
        access. You can create BPA exclusions for VPCs and subnets even when BPA is not enabled on the account to ensure
        that there is no traffic disruption to the exclusions when VPC BPA is turned on. To learn more about VPC BPA,
        see Block public access to VPCs and subnets in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeVpcBlockPublicAccessExclusions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeVpcBlockPublicAccessExclusionsRequest
                        | ActionDescribeVpcBlockPublicAccessExclusionsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def modify_vpc_block_public_access_exclusion(
        self,
        body: ActionModifyVpcBlockPublicAccessExclusionRequest | ActionModifyVpcBlockPublicAccessExclusionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modify VPC Block Public Access (BPA) exclusions. A VPC BPA exclusion is a mode that can be applied to a
        single VPC or subnet that exempts it from the account’s BPA mode and will allow bidirectional or egress-only
        access. You can create BPA exclusions for VPCs and subnets even when BPA is not enabled on the account to ensure
        that there is no traffic disruption to the exclusions when VPC BPA is turned on.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyVpcBlockPublicAccessExclusion"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionModifyVpcBlockPublicAccessExclusionRequest
                        | ActionModifyVpcBlockPublicAccessExclusionRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
