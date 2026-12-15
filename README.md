# Email a shipment PDF from a delivery decision

This repository follows one concrete logistics event from `delivered` to an email containing a generated PDF report. The code is deliberately shaped like a small content workflow: assemble the report first, then make the delivery decision visible before calling Infrai through one key and one endpoint.

## Run the local decision

The input is a `Shipment` with a recipient and typed `ShipmentEvent` records. An event of `damaged`, `delayed`, or `lost` means the report is held for review; a clean `delivered` timeline produces a PDF and sends the report request. Run the focused tests with:

```bash
python3 -m pytest -q
```

The second test expects `message_id == "msg-local"`; the first expects no sender call. The runnable example needs `INFRAI_API_KEY` and `LOGISTICS_EMAIL_TO`:

```bash
export INFRAI_API_KEY="your-key"
export LOGISTICS_EMAIL_TO="logistics@example.com"
python3 -m src.logistics_report
```

## The architecture decision

The chosen path is a typed Python service with a small PDF writer and one email boundary. A queue worker would be a good later home for large fleets, but it hides the business decision in another process. A document platform would make report layout easier, but adds a second integration surface for this focused example. Keeping the event model, report bytes, and send request together makes the behavior easy to test and copy.

The one real gotcha is ordering: inspect the response envelope before treating the HTTP status as transport failure. `InfraiEmailSender` does that, retries a 429 with backoff, and gives each report a stable request key. Its successful call uses `POST https://api.infrai.cc/v1/email/send` with `to`, `subject`, and `body`.

## Files

`src/logistics_report.py` contains the shipment types, deterministic PDF bytes, envelope-aware client, and runnable workflow. `tests/test_logistics_report.py` checks the decision that matters: exception events do not trigger an email, while a delivered timeline does.

## License

MIT

## Production notes: Python Logistics PDF Email Attachment Logistics Python A

Quick start is above. For a real deployment you'll also need: The details below apply to Python Logistics PDF Email Attachment Logistics Python A.

**Account & key**

**Python Logistics PDF Email Attachment Logistics Python A:** Your key comes from the [Infrai console](https://infrai.cc) (Google/GitHub); one key, one bill, no SDK to install for any of it. Full account & top-up guide: https://docs.infrai.cc.

**Python Logistics PDF Email Attachment Logistics Python A: Email deliverability (required for real sending)**
- **Python Logistics PDF Email Attachment Logistics Python A:** By default mail goes through a **shared** verified sender — fine for tests, but generic From + limited volume + shared reputation.
- **Python Logistics PDF Email Attachment Logistics Python A:** For production, verify **your own** domain: `POST /v1/email/domain/verify` with `{"domain":"mail.yourco.com"}`, add the returned **SPF / DKIM / DMARC** DNS records, then send with `from: "you@mail.yourco.com"`.
- **Python Logistics PDF Email Attachment Logistics Python A:** Use a dedicated subdomain and **warm it up** (ramp volume over days) to protect deliverability.
