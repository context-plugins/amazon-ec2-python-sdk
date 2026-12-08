<!-- Generated file — do not edit; regenerated with the SDK. -->

# AddressTransferApi — operations

Accessor: `client.address_transfer_api` · Source: `amazon_ec2/apis/address_transfer_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.address_transfer_api.accept_address_transfer

- **Route**: `POST /?Action=AcceptAddressTransfer`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def accept_address_transfer(body: ActionAcceptAddressTransferRequest | ActionAcceptAddressTransferRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionAcceptAddressTransferRequest` | `amazon_ec2/models/action_accept_address_transfer_request.py` |
| `ActionAcceptAddressTransferRequestDict` | `amazon_ec2/models/action_accept_address_transfer_request.py` |

### client.address_transfer_api.describe_address_transfers

- **Route**: `POST /?Action=DescribeAddressTransfers`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_address_transfers(body: ActionDescribeAddressTransfersRequest | ActionDescribeAddressTransfersRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeAddressTransfersRequest` | `amazon_ec2/models/action_describe_address_transfers_request.py` |
| `ActionDescribeAddressTransfersRequestDict` | `amazon_ec2/models/action_describe_address_transfers_request.py` |

### client.address_transfer_api.disable_address_transfer

- **Route**: `POST /?Action=DisableAddressTransfer`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disable_address_transfer(body: ActionDisableAddressTransferRequest | ActionDisableAddressTransferRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDisableAddressTransferRequest` | `amazon_ec2/models/action_disable_address_transfer_request.py` |
| `ActionDisableAddressTransferRequestDict` | `amazon_ec2/models/action_disable_address_transfer_request.py` |

### client.address_transfer_api.enable_address_transfer

- **Route**: `POST /?Action=EnableAddressTransfer`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def enable_address_transfer(body: ActionEnableAddressTransferRequest | ActionEnableAddressTransferRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionEnableAddressTransferRequest` | `amazon_ec2/models/action_enable_address_transfer_request.py` |
| `ActionEnableAddressTransferRequestDict` | `amazon_ec2/models/action_enable_address_transfer_request.py` |

