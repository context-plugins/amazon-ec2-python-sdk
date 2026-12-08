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
from ..models.action_create_vpc_encryption_control_request import (
    ActionCreateVpcEncryptionControlRequest,
    ActionCreateVpcEncryptionControlRequestDict,
)
from ..models.action_delete_vpc_encryption_control_request import (
    ActionDeleteVpcEncryptionControlRequest,
    ActionDeleteVpcEncryptionControlRequestDict,
)
from ..models.action_describe_vpc_encryption_controls_request import (
    ActionDescribeVpcEncryptionControlsRequest,
    ActionDescribeVpcEncryptionControlsRequestDict,
)
from ..models.action_modify_vpc_encryption_control_request import (
    ActionModifyVpcEncryptionControlRequest,
    ActionModifyVpcEncryptionControlRequestDict,
)
from ..server.server import Server


class VpcEncryptionControlApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = VpcEncryptionControlApiWithRawResponse(client, server, auth)

    def create_vpc_encryption_control(
        self,
        body: ActionCreateVpcEncryptionControlRequest | ActionCreateVpcEncryptionControlRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a VPC Encryption Control configuration for a specified VPC. VPC Encryption Control enables you to
        enforce encryption for all data in transit within and between VPCs to meet compliance requirements for standards
        like HIPAA, FedRAMP, and PCI DSS. For more information, see Enforce VPC encryption in transit in the Amazon VPC
        User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_vpc_encryption_control(body, request_options=request_options))

    def delete_vpc_encryption_control(
        self,
        body: ActionDeleteVpcEncryptionControlRequest | ActionDeleteVpcEncryptionControlRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a VPC Encryption Control configuration. This removes the encryption policy enforcement from the
        specified VPC. For more information, see Enforce VPC encryption in transit in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_vpc_encryption_control(body, request_options=request_options))

    def describe_vpc_encryption_controls(
        self,
        body: ActionDescribeVpcEncryptionControlsRequest | ActionDescribeVpcEncryptionControlsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more VPC Encryption Control configurations. VPC Encryption Control enables you to enforce
        encryption for all data in transit within and between VPCs to meet compliance requirements You can filter the
        results to return information about specific encryption controls or VPCs. For more information, see Enforce VPC
        encryption in transit in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_vpc_encryption_controls(body, request_options=request_options))

    def modify_vpc_encryption_control(
        self,
        body: ActionModifyVpcEncryptionControlRequest | ActionModifyVpcEncryptionControlRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the encryption control configuration for a VPC. You can update the encryption mode and exclusion
        settings for various gateway types and peering connections. For more information, see Enforce VPC encryption in
        transit in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_vpc_encryption_control(body, request_options=request_options))

    @property
    def with_raw_response(self) -> VpcEncryptionControlApiWithRawResponse:
        return self._with_raw_response


class AsyncVpcEncryptionControlApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncVpcEncryptionControlApiWithRawResponse(client, server, auth)

    async def create_vpc_encryption_control(
        self,
        body: ActionCreateVpcEncryptionControlRequest | ActionCreateVpcEncryptionControlRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a VPC Encryption Control configuration for a specified VPC. VPC Encryption Control enables you to
        enforce encryption for all data in transit within and between VPCs to meet compliance requirements for standards
        like HIPAA, FedRAMP, and PCI DSS. For more information, see Enforce VPC encryption in transit in the Amazon VPC
        User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_vpc_encryption_control(body, request_options=request_options)
        )

    async def delete_vpc_encryption_control(
        self,
        body: ActionDeleteVpcEncryptionControlRequest | ActionDeleteVpcEncryptionControlRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a VPC Encryption Control configuration. This removes the encryption policy enforcement from the
        specified VPC. For more information, see Enforce VPC encryption in transit in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_vpc_encryption_control(body, request_options=request_options)
        )

    async def describe_vpc_encryption_controls(
        self,
        body: ActionDescribeVpcEncryptionControlsRequest | ActionDescribeVpcEncryptionControlsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes one or more VPC Encryption Control configurations. VPC Encryption Control enables you to enforce
        encryption for all data in transit within and between VPCs to meet compliance requirements You can filter the
        results to return information about specific encryption controls or VPCs. For more information, see Enforce VPC
        encryption in transit in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_vpc_encryption_controls(body, request_options=request_options)
        )

    async def modify_vpc_encryption_control(
        self,
        body: ActionModifyVpcEncryptionControlRequest | ActionModifyVpcEncryptionControlRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the encryption control configuration for a VPC. You can update the encryption mode and exclusion
        settings for various gateway types and peering connections. For more information, see Enforce VPC encryption in
        transit in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.modify_vpc_encryption_control(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncVpcEncryptionControlApiWithRawResponse:
        return self._with_raw_response


class VpcEncryptionControlApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_vpc_encryption_control(
        self,
        body: ActionCreateVpcEncryptionControlRequest | ActionCreateVpcEncryptionControlRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a VPC Encryption Control configuration for a specified VPC. VPC Encryption Control enables you to
        enforce encryption for all data in transit within and between VPCs to meet compliance requirements for standards
        like HIPAA, FedRAMP, and PCI DSS. For more information, see Enforce VPC encryption in transit in the Amazon VPC
        User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateVpcEncryptionControl"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateVpcEncryptionControlRequest | ActionCreateVpcEncryptionControlRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_vpc_encryption_control(
        self,
        body: ActionDeleteVpcEncryptionControlRequest | ActionDeleteVpcEncryptionControlRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes a VPC Encryption Control configuration. This removes the encryption policy enforcement from the
        specified VPC. For more information, see Enforce VPC encryption in transit in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteVpcEncryptionControl"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteVpcEncryptionControlRequest | ActionDeleteVpcEncryptionControlRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_vpc_encryption_controls(
        self,
        body: ActionDescribeVpcEncryptionControlsRequest | ActionDescribeVpcEncryptionControlsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more VPC Encryption Control configurations. VPC Encryption Control enables you to enforce
        encryption for all data in transit within and between VPCs to meet compliance requirements You can filter the
        results to return information about specific encryption controls or VPCs. For more information, see Enforce VPC
        encryption in transit in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeVpcEncryptionControls"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeVpcEncryptionControlsRequest | ActionDescribeVpcEncryptionControlsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def modify_vpc_encryption_control(
        self,
        body: ActionModifyVpcEncryptionControlRequest | ActionModifyVpcEncryptionControlRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies the encryption control configuration for a VPC. You can update the encryption mode and exclusion
        settings for various gateway types and peering connections. For more information, see Enforce VPC encryption in
        transit in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyVpcEncryptionControl"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyVpcEncryptionControlRequest | ActionModifyVpcEncryptionControlRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncVpcEncryptionControlApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_vpc_encryption_control(
        self,
        body: ActionCreateVpcEncryptionControlRequest | ActionCreateVpcEncryptionControlRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a VPC Encryption Control configuration for a specified VPC. VPC Encryption Control enables you to
        enforce encryption for all data in transit within and between VPCs to meet compliance requirements for standards
        like HIPAA, FedRAMP, and PCI DSS. For more information, see Enforce VPC encryption in transit in the Amazon VPC
        User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateVpcEncryptionControl"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateVpcEncryptionControlRequest | ActionCreateVpcEncryptionControlRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_vpc_encryption_control(
        self,
        body: ActionDeleteVpcEncryptionControlRequest | ActionDeleteVpcEncryptionControlRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes a VPC Encryption Control configuration. This removes the encryption policy enforcement from the
        specified VPC. For more information, see Enforce VPC encryption in transit in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteVpcEncryptionControl"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteVpcEncryptionControlRequest | ActionDeleteVpcEncryptionControlRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_vpc_encryption_controls(
        self,
        body: ActionDescribeVpcEncryptionControlsRequest | ActionDescribeVpcEncryptionControlsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes one or more VPC Encryption Control configurations. VPC Encryption Control enables you to enforce
        encryption for all data in transit within and between VPCs to meet compliance requirements You can filter the
        results to return information about specific encryption controls or VPCs. For more information, see Enforce VPC
        encryption in transit in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeVpcEncryptionControls"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeVpcEncryptionControlsRequest | ActionDescribeVpcEncryptionControlsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def modify_vpc_encryption_control(
        self,
        body: ActionModifyVpcEncryptionControlRequest | ActionModifyVpcEncryptionControlRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies the encryption control configuration for a VPC. You can update the encryption mode and exclusion
        settings for various gateway types and peering connections. For more information, see Enforce VPC encryption in
        transit in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyVpcEncryptionControl"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyVpcEncryptionControlRequest | ActionModifyVpcEncryptionControlRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
