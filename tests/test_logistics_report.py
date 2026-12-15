from src.logistics_report import Shipment, ShipmentEvent, email_shipment_report


class RecordingSender:
    def __init__(self):
        self.calls = []

    def send(self, payload, request_id):
        self.calls.append((payload, request_id))
        return {"message_id": "msg-local"}


def test_exception_stops_report_email():
        sender = RecordingSender()
        shipment = Shipment("SHP-9", "ops@example.com", (ShipmentEvent("damaged", "2026-10-25T09:00:00Z", "Box wet"),))
        assert email_shipment_report(shipment, sender) is None
        assert sender.calls == []

def test_delivered_shipment_sends_report():
        sender = RecordingSender()
        shipment = Shipment("SHP-10", "ops@example.com", (ShipmentEvent("delivered", "2026-10-25T09:00:00Z", "Signed"),))
        result = email_shipment_report(shipment, sender)
        assert result["message_id"] == "msg-local"
        assert sender.calls[0][0]["to"] == "ops@example.com"
