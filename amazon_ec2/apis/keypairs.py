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
from ..models.action_create_key_pair_request import ActionCreateKeyPairRequest, ActionCreateKeyPairRequestDict
from ..models.action_delete_key_pair_request import ActionDeleteKeyPairRequest, ActionDeleteKeyPairRequestDict
from ..models.action_describe_key_pairs_request import ActionDescribeKeyPairsRequest, ActionDescribeKeyPairsRequestDict
from ..models.action_import_key_pair_request import ActionImportKeyPairRequest, ActionImportKeyPairRequestDict
from ..server.server import Server


class Keypairs:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = KeypairsWithRawResponse(client, server, auth)

    def create_key_pair(
        self,
        body: ActionCreateKeyPairRequest | ActionCreateKeyPairRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an ED25519 or 2048-bit RSA key pair with the specified name and in the specified format. Amazon EC2
        stores the public key and displays the private key for you to save to a file. The private key is returned as an
        unencrypted PEM encoded PKCS#1 private key or an unencrypted PPK formatted private key for use with PuTTY. If a
        key with the specified name already exists, Amazon EC2 returns an error. The key pair returned to you is
        available only in the Amazon Web Services Region in which you create it. If you prefer, you can create your own
        key pair using a third-party tool and upload it to any Region using ImportKeyPair. You can have up to 5,000 key
        pairs per Amazon Web Services Region. For more information, see Amazon EC2 key pairs in the Amazon EC2 User
        Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_key_pair(body, request_options=request_options))

    def delete_key_pair(
        self,
        body: ActionDeleteKeyPairRequest | ActionDeleteKeyPairRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified key pair, by removing the public key from Amazon EC2.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_key_pair(body, request_options=request_options))

    def describe_key_pairs(
        self,
        body: ActionDescribeKeyPairsRequest | ActionDescribeKeyPairsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified key pairs or all of your key pairs. For more information about key pairs, see Amazon
        EC2 key pairs in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_key_pairs(body, request_options=request_options))

    def import_key_pair(
        self,
        body: ActionImportKeyPairRequest | ActionImportKeyPairRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Imports the public key from an RSA or ED25519 key pair that you created using a third-party tool. You give
        Amazon Web Services only the public key. The private key is never transferred between you and Amazon Web
        Services. For more information about the requirements for importing a key pair, see Create a key pair and import
        the public key to Amazon EC2 in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.import_key_pair(body, request_options=request_options))

    @property
    def with_raw_response(self) -> KeypairsWithRawResponse:
        return self._with_raw_response


class AsyncKeypairs:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncKeypairsWithRawResponse(client, server, auth)

    async def create_key_pair(
        self,
        body: ActionCreateKeyPairRequest | ActionCreateKeyPairRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an ED25519 or 2048-bit RSA key pair with the specified name and in the specified format. Amazon EC2
        stores the public key and displays the private key for you to save to a file. The private key is returned as an
        unencrypted PEM encoded PKCS#1 private key or an unencrypted PPK formatted private key for use with PuTTY. If a
        key with the specified name already exists, Amazon EC2 returns an error. The key pair returned to you is
        available only in the Amazon Web Services Region in which you create it. If you prefer, you can create your own
        key pair using a third-party tool and upload it to any Region using ImportKeyPair. You can have up to 5,000 key
        pairs per Amazon Web Services Region. For more information, see Amazon EC2 key pairs in the Amazon EC2 User
        Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_key_pair(body, request_options=request_options))

    async def delete_key_pair(
        self,
        body: ActionDeleteKeyPairRequest | ActionDeleteKeyPairRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified key pair, by removing the public key from Amazon EC2.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_key_pair(body, request_options=request_options))

    async def describe_key_pairs(
        self,
        body: ActionDescribeKeyPairsRequest | ActionDescribeKeyPairsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified key pairs or all of your key pairs. For more information about key pairs, see Amazon
        EC2 key pairs in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_key_pairs(body, request_options=request_options))

    async def import_key_pair(
        self,
        body: ActionImportKeyPairRequest | ActionImportKeyPairRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Imports the public key from an RSA or ED25519 key pair that you created using a third-party tool. You give
        Amazon Web Services only the public key. The private key is never transferred between you and Amazon Web
        Services. For more information about the requirements for importing a key pair, see Create a key pair and import
        the public key to Amazon EC2 in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.import_key_pair(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncKeypairsWithRawResponse:
        return self._with_raw_response


class KeypairsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_key_pair(
        self,
        body: ActionCreateKeyPairRequest | ActionCreateKeyPairRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates an ED25519 or 2048-bit RSA key pair with the specified name and in the specified format. Amazon EC2
        stores the public key and displays the private key for you to save to a file. The private key is returned as an
        unencrypted PEM encoded PKCS#1 private key or an unencrypted PPK formatted private key for use with PuTTY. If a
        key with the specified name already exists, Amazon EC2 returns an error. The key pair returned to you is
        available only in the Amazon Web Services Region in which you create it. If you prefer, you can create your own
        key pair using a third-party tool and upload it to any Region using ImportKeyPair. You can have up to 5,000 key
        pairs per Amazon Web Services Region. For more information, see Amazon EC2 key pairs in the Amazon EC2 User
        Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateKeyPair"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateKeyPairRequest | ActionCreateKeyPairRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_key_pair(
        self,
        body: ActionDeleteKeyPairRequest | ActionDeleteKeyPairRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified key pair, by removing the public key from Amazon EC2.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteKeyPair"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteKeyPairRequest | ActionDeleteKeyPairRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_key_pairs(
        self,
        body: ActionDescribeKeyPairsRequest | ActionDescribeKeyPairsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified key pairs or all of your key pairs. For more information about key pairs, see Amazon
        EC2 key pairs in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeKeyPairs"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeKeyPairsRequest | ActionDescribeKeyPairsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def import_key_pair(
        self,
        body: ActionImportKeyPairRequest | ActionImportKeyPairRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Imports the public key from an RSA or ED25519 key pair that you created using a third-party tool. You give
        Amazon Web Services only the public key. The private key is never transferred between you and Amazon Web
        Services. For more information about the requirements for importing a key pair, see Create a key pair and import
        the public key to Amazon EC2 in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ImportKeyPair"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionImportKeyPairRequest | ActionImportKeyPairRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncKeypairsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_key_pair(
        self,
        body: ActionCreateKeyPairRequest | ActionCreateKeyPairRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates an ED25519 or 2048-bit RSA key pair with the specified name and in the specified format. Amazon EC2
        stores the public key and displays the private key for you to save to a file. The private key is returned as an
        unencrypted PEM encoded PKCS#1 private key or an unencrypted PPK formatted private key for use with PuTTY. If a
        key with the specified name already exists, Amazon EC2 returns an error. The key pair returned to you is
        available only in the Amazon Web Services Region in which you create it. If you prefer, you can create your own
        key pair using a third-party tool and upload it to any Region using ImportKeyPair. You can have up to 5,000 key
        pairs per Amazon Web Services Region. For more information, see Amazon EC2 key pairs in the Amazon EC2 User
        Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateKeyPair"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateKeyPairRequest | ActionCreateKeyPairRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_key_pair(
        self,
        body: ActionDeleteKeyPairRequest | ActionDeleteKeyPairRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified key pair, by removing the public key from Amazon EC2.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteKeyPair"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteKeyPairRequest | ActionDeleteKeyPairRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_key_pairs(
        self,
        body: ActionDescribeKeyPairsRequest | ActionDescribeKeyPairsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified key pairs or all of your key pairs. For more information about key pairs, see Amazon
        EC2 key pairs in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeKeyPairs"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeKeyPairsRequest | ActionDescribeKeyPairsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def import_key_pair(
        self,
        body: ActionImportKeyPairRequest | ActionImportKeyPairRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Imports the public key from an RSA or ED25519 key pair that you created using a third-party tool. You give
        Amazon Web Services only the public key. The private key is never transferred between you and Amazon Web
        Services. For more information about the requirements for importing a key pair, see Create a key pair and import
        the public key to Amazon EC2 in the Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ImportKeyPair"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionImportKeyPairRequest | ActionImportKeyPairRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
