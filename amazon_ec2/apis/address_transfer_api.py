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
from ..models.action_accept_address_transfer_request import (
    ActionAcceptAddressTransferRequest,
    ActionAcceptAddressTransferRequestDict,
)
from ..models.action_describe_address_transfers_request import (
    ActionDescribeAddressTransfersRequest,
    ActionDescribeAddressTransfersRequestDict,
)
from ..models.action_disable_address_transfer_request import (
    ActionDisableAddressTransferRequest,
    ActionDisableAddressTransferRequestDict,
)
from ..models.action_enable_address_transfer_request import (
    ActionEnableAddressTransferRequest,
    ActionEnableAddressTransferRequestDict,
)
from ..server.server import Server


class AddressTransferApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AddressTransferApiWithRawResponse(client, server, auth)

    def accept_address_transfer(
        self,
        body: ActionAcceptAddressTransferRequest | ActionAcceptAddressTransferRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Accepts an Elastic IP address transfer. For more information, see Accept a transferred Elastic IP address in
        the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.accept_address_transfer(body, request_options=request_options))

    def describe_address_transfers(
        self,
        body: ActionDescribeAddressTransfersRequest | ActionDescribeAddressTransfersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes an Elastic IP address transfer. For more information, see Transfer Elastic IP addresses in the
        Amazon VPC User Guide. When you transfer an Elastic IP address, there is a two-step handshake between the source
        and transfer Amazon Web Services accounts. When the source account starts the transfer, the transfer account has
        seven days to accept the Elastic IP address transfer. During those seven days, the source account can view the
        pending transfer by using this action. After seven days, the transfer expires and ownership of the Elastic IP
        address returns to the source account. Accepted transfers are visible to the source account for 14 days after
        the transfers have been accepted.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_address_transfers(body, request_options=request_options))

    def disable_address_transfer(
        self,
        body: ActionDisableAddressTransferRequest | ActionDisableAddressTransferRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Disables Elastic IP address transfer. For more information, see Transfer Elastic IP addresses in the Amazon
        VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.disable_address_transfer(body, request_options=request_options))

    def enable_address_transfer(
        self,
        body: ActionEnableAddressTransferRequest | ActionEnableAddressTransferRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Enables Elastic IP address transfer. For more information, see Transfer Elastic IP addresses in the Amazon
        VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.enable_address_transfer(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AddressTransferApiWithRawResponse:
        return self._with_raw_response


class AsyncAddressTransferApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAddressTransferApiWithRawResponse(client, server, auth)

    async def accept_address_transfer(
        self,
        body: ActionAcceptAddressTransferRequest | ActionAcceptAddressTransferRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Accepts an Elastic IP address transfer. For more information, see Accept a transferred Elastic IP address in
        the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.accept_address_transfer(body, request_options=request_options))

    async def describe_address_transfers(
        self,
        body: ActionDescribeAddressTransfersRequest | ActionDescribeAddressTransfersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes an Elastic IP address transfer. For more information, see Transfer Elastic IP addresses in the
        Amazon VPC User Guide. When you transfer an Elastic IP address, there is a two-step handshake between the source
        and transfer Amazon Web Services accounts. When the source account starts the transfer, the transfer account has
        seven days to accept the Elastic IP address transfer. During those seven days, the source account can view the
        pending transfer by using this action. After seven days, the transfer expires and ownership of the Elastic IP
        address returns to the source account. Accepted transfers are visible to the source account for 14 days after
        the transfers have been accepted.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_address_transfers(body, request_options=request_options))

    async def disable_address_transfer(
        self,
        body: ActionDisableAddressTransferRequest | ActionDisableAddressTransferRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Disables Elastic IP address transfer. For more information, see Transfer Elastic IP addresses in the Amazon
        VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.disable_address_transfer(body, request_options=request_options))

    async def enable_address_transfer(
        self,
        body: ActionEnableAddressTransferRequest | ActionEnableAddressTransferRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Enables Elastic IP address transfer. For more information, see Transfer Elastic IP addresses in the Amazon
        VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.enable_address_transfer(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAddressTransferApiWithRawResponse:
        return self._with_raw_response


class AddressTransferApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def accept_address_transfer(
        self,
        body: ActionAcceptAddressTransferRequest | ActionAcceptAddressTransferRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Accepts an Elastic IP address transfer. For more information, see Accept a transferred Elastic IP address in
        the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AcceptAddressTransfer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionAcceptAddressTransferRequest | ActionAcceptAddressTransferRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_address_transfers(
        self,
        body: ActionDescribeAddressTransfersRequest | ActionDescribeAddressTransfersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes an Elastic IP address transfer. For more information, see Transfer Elastic IP addresses in the
        Amazon VPC User Guide. When you transfer an Elastic IP address, there is a two-step handshake between the source
        and transfer Amazon Web Services accounts. When the source account starts the transfer, the transfer account has
        seven days to accept the Elastic IP address transfer. During those seven days, the source account can view the
        pending transfer by using this action. After seven days, the transfer expires and ownership of the Elastic IP
        address returns to the source account. Accepted transfers are visible to the source account for 14 days after
        the transfers have been accepted.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeAddressTransfers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeAddressTransfersRequest | ActionDescribeAddressTransfersRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def disable_address_transfer(
        self,
        body: ActionDisableAddressTransferRequest | ActionDisableAddressTransferRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Disables Elastic IP address transfer. For more information, see Transfer Elastic IP addresses in the Amazon
        VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisableAddressTransfer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDisableAddressTransferRequest | ActionDisableAddressTransferRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def enable_address_transfer(
        self,
        body: ActionEnableAddressTransferRequest | ActionEnableAddressTransferRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Enables Elastic IP address transfer. For more information, see Transfer Elastic IP addresses in the Amazon
        VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=EnableAddressTransfer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionEnableAddressTransferRequest | ActionEnableAddressTransferRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncAddressTransferApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def accept_address_transfer(
        self,
        body: ActionAcceptAddressTransferRequest | ActionAcceptAddressTransferRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Accepts an Elastic IP address transfer. For more information, see Accept a transferred Elastic IP address in
        the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AcceptAddressTransfer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionAcceptAddressTransferRequest | ActionAcceptAddressTransferRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_address_transfers(
        self,
        body: ActionDescribeAddressTransfersRequest | ActionDescribeAddressTransfersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes an Elastic IP address transfer. For more information, see Transfer Elastic IP addresses in the
        Amazon VPC User Guide. When you transfer an Elastic IP address, there is a two-step handshake between the source
        and transfer Amazon Web Services accounts. When the source account starts the transfer, the transfer account has
        seven days to accept the Elastic IP address transfer. During those seven days, the source account can view the
        pending transfer by using this action. After seven days, the transfer expires and ownership of the Elastic IP
        address returns to the source account. Accepted transfers are visible to the source account for 14 days after
        the transfers have been accepted.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeAddressTransfers"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeAddressTransfersRequest | ActionDescribeAddressTransfersRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def disable_address_transfer(
        self,
        body: ActionDisableAddressTransferRequest | ActionDisableAddressTransferRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Disables Elastic IP address transfer. For more information, see Transfer Elastic IP addresses in the Amazon
        VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisableAddressTransfer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDisableAddressTransferRequest | ActionDisableAddressTransferRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def enable_address_transfer(
        self,
        body: ActionEnableAddressTransferRequest | ActionEnableAddressTransferRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Enables Elastic IP address transfer. For more information, see Transfer Elastic IP addresses in the Amazon
        VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=EnableAddressTransfer"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionEnableAddressTransferRequest | ActionEnableAddressTransferRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
