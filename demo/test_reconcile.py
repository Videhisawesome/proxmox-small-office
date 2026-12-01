import unittest

from reconcile import enrich_ap, plan_bindings


class ReconciliationTests(unittest.TestCase):
    def test_dhcp_reuse_detaches_old_owner_before_binding_new(self):
        plan = plan_bindings(
            {"device-a": "192.0.2.10", "device-b": "192.0.2.11"},
            {"device-b": "192.0.2.10"},
        )
        self.assertEqual(plan.detach, {"device-a": "192.0.2.10", "device-b": "192.0.2.11"})
        self.assertEqual(plan.attach, {"device-b": "192.0.2.10"})

    def test_identical_snapshot_needs_no_write(self):
        devices = {"device-a": "192.0.2.10"}
        plan = plan_bindings(devices, devices)
        self.assertFalse(plan.detach or plan.attach)

    def test_ambiguous_ownership_refuses_change(self):
        with self.assertRaises(ValueError):
            plan_bindings({}, {"device-a": "192.0.2.10", "device-b": "192.0.2.10"})

    def test_partial_ap_snapshot_does_not_change_presence_or_manual_name(self):
        inventory = {
            "device-a": {"present": True, "name": "Manual label"},
            "device-b": {"present": True, "name": "Wired device"},
        }
        result = enrich_ap(inventory, {"device-a": ("lab-ap", "5 GHz")})
        self.assertEqual(result["device-a"]["name"], "Manual label")
        self.assertEqual(result["device-a"]["band"], "5 GHz")
        self.assertEqual(result["device-b"], inventory["device-b"])
        self.assertNotIn("band", inventory["device-a"])

    def test_unknown_sighting_does_not_create_device(self):
        self.assertEqual(enrich_ap({}, {"device-c": ("lab-ap", "5 GHz")}), {})
