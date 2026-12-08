<!-- Generated file — do not edit; regenerated with the SDK. -->

# DeclarativePoliciesReportApi — operations

Accessor: `client.declarative_policies_report_api` · Source: `amazon_ec2/apis/declarative_policies_report_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.declarative_policies_report_api.cancel_declarative_policies_report

- **Route**: `POST /?Action=CancelDeclarativePoliciesReport`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def cancel_declarative_policies_report(body: ActionCancelDeclarativePoliciesReportRequest | ActionCancelDeclarativePoliciesReportRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCancelDeclarativePoliciesReportRequest` | `amazon_ec2/models/action_cancel_declarative_policies_report_request.py` |
| `ActionCancelDeclarativePoliciesReportRequestDict` | `amazon_ec2/models/action_cancel_declarative_policies_report_request.py` |

### client.declarative_policies_report_api.describe_declarative_policies_reports

- **Route**: `POST /?Action=DescribeDeclarativePoliciesReports`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_declarative_policies_reports(body: ActionDescribeDeclarativePoliciesReportsRequest | ActionDescribeDeclarativePoliciesReportsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeDeclarativePoliciesReportsRequest` | `amazon_ec2/models/action_describe_declarative_policies_reports_request.py` |
| `ActionDescribeDeclarativePoliciesReportsRequestDict` | `amazon_ec2/models/action_describe_declarative_policies_reports_request.py` |

### client.declarative_policies_report_api.start_declarative_policies_report

- **Route**: `POST /?Action=StartDeclarativePoliciesReport`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_declarative_policies_report(body: ActionStartDeclarativePoliciesReportRequest | ActionStartDeclarativePoliciesReportRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionStartDeclarativePoliciesReportRequest` | `amazon_ec2/models/action_start_declarative_policies_report_request.py` |
| `ActionStartDeclarativePoliciesReportRequestDict` | `amazon_ec2/models/action_start_declarative_policies_report_request.py` |

