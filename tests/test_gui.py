"""Unit test lapisan GUI (butuh display). Dilewati otomatis bila Tk tidak tersedia.

Tes ini TIDAK menguji logika Boolean/kebijakan (sudah diuji modul aslinya);
yang diuji adalah kontrak GUI: setiap kontrol memanggil simulasi asli dan
tampilan mengikuti state setelah refresh().
"""

import unittest

from config import default_config

_root = None
TK_AVAILABLE = False
try:
    import tkinter as tk

    _probe = tk.Tk()
    _probe.withdraw()
    _root = _probe
    TK_AVAILABLE = True
except Exception:  # pragma: no cover - lingkungan tanpa display
    TK_AVAILABLE = False


@unittest.skipUnless(TK_AVAILABLE, "Tkinter/display tidak tersedia")
class TestGuiStateSync(unittest.TestCase):
    """Memastikan GUI tidak menyimpan salinan state sendiri."""

    @classmethod
    def setUpClass(cls) -> None:
        import gui

        cls.gui = gui
        assert _root is not None
        cls.root = _root
        cls.app = gui.SmartHomeApp(cls.root)
        cls.root.update_idletasks()

    @classmethod
    def tearDownClass(cls) -> None:
        cls.root.destroy()

    def test_three_pages_exist(self) -> None:
        self.assertEqual(sorted(self.app.pages), ["dashboard", "logic", "settings"])

    def test_sensor_toggle_updates_simulation(self) -> None:
        self.app.on_sensor("door_open", True)
        self.assertTrue(self.app.home.state.door_open)
        self.app.on_sensor("door_open", False)
        self.assertFalse(self.app.home.state.door_open)

    def test_alarm_follows_security_rule(self) -> None:
        from security import evaluate_security

        self.app.on_security_mode(True)
        self.app.on_sensor("motion_detected", True)
        expected = evaluate_security(True, self.app.home.state.door_open, True).alarm_active
        self.assertEqual(expected, self.app.home.state.security_mode and True)
        self.assertEqual(self.app.rule_widgets[0]["pill"].cget("text"),
                         "ALARM AKTIF" if expected else "ALARM MATI")
        self.app.on_sensor("motion_detected", False)
        self.app.on_security_mode(False)

    def test_lighting_toggle_drives_conditional_device(self) -> None:
        self.app.on_lighting_mode_value("AUTO")
        self.app.on_sensor("occupied", True)
        self.app.on_sensor("dark", True)
        self.assertTrue(self.app.home.manager.find("Main Lighting").is_on)
        self.app.on_sensor("dark", False)
        self.assertFalse(self.app.home.manager.find("Main Lighting").is_on)

    def test_essential_device_cannot_be_switched_off(self) -> None:
        self.app.on_device("Refrigerator")
        self.assertTrue(self.app.home.manager.find("Refrigerator").is_on)

    def test_energy_saving_blocks_nonessential(self) -> None:
        self.app.on_energy_saving(False)
        self.app.on_device("Television")
        self.assertTrue(self.app.home.manager.find("Television").is_on)
        self.app.on_energy_saving(True)
        self.assertFalse(self.app.home.manager.find("Television").is_on)
        self.app.on_energy_saving(False)

    def test_appliance_count_matches_simulation(self) -> None:
        on = sum(1 for d in self.app.home.manager.devices if d.is_on)
        self.assertIn(f"{on} /", self.app.stat["devices"][0].cget("text"))

    def test_all_operators_render_correct_arity(self) -> None:
        from boolean_operations import OPERATOR_NAMES, operator_arity, truth_table

        for name in OPERATOR_NAMES:
            self.app.select_operator(name)
            rows = self.app.truth_table.get_children()
            self.assertEqual(len(rows), 2 ** operator_arity(name))
            shown = [tuple(self.app.truth_table.item(r, "values")[:-1]) for r in rows]
            expected = [tuple(str(int(v)) for v in inputs) for inputs, _ in truth_table(name)]
            self.assertEqual(shown, expected)
            outputs = [self.app.truth_table.item(r, "values")[-1] for r in rows]
            self.assertEqual(outputs, [str(int(o)) for _, o in truth_table(name)])

    def test_operator_result_matches_module(self) -> None:
        from boolean_operations import evaluate_operator

        self.app.select_operator("NOT")
        expected = evaluate_operator("NOT", self.app.input_a)
        self.assertEqual(self.app.output_label.cget("text"),
                         f"NOT({int(self.app.input_a)}) = {int(expected)}")

    def test_rules_mirror_application_state(self) -> None:
        state = self.app.home.state
        self.app.refresh_all()
        self.assertEqual(len(self.app.rule_widgets), 8)
        expressions = [w["expr"].cget("text") for w in self.app.rule_widgets]
        self.assertIn("alarm_active = security_mode AND (door_open OR motion_detected)",
                      expressions)
        self.assertTrue(any("lamp_on = occupied AND dark" in e for e in expressions))
        self.assertTrue(any("nonessential_allowed = occupied AND NOT energy_saving_mode" in e
                            for e in expressions))
        self.app.on_sensor("door_open", True)
        self.assertIn("door_open=1", self.app.rule_widgets[0]["values"].cget("text"))
        self.app.on_sensor("door_open", False)
        self.assertFalse(state.door_open)

    def test_reset_restores_initial_state_and_widgets(self) -> None:
        self.app.on_security_mode(True)
        self.app.on_sensor("dark", True)
        self.app.on_device("Television")
        self.app.on_advance()
        self.app.home = self.app._new_home()
        self.app._rebuild_device_rows()
        self.app.refresh_all()
        self.root.update_idletasks()
        state = self.app.home.state
        self.assertFalse(state.security_mode)
        self.assertFalse(state.dark)
        self.assertFalse(self.app.home.manager.find("Television").is_on)
        on_names = [d.spec.name for d in self.app.home.manager.devices if d.is_on]
        self.assertEqual(on_names, ["Refrigerator"])
        self.assertEqual(len(self.app.device_rows), 5)
        # widget hasil rebuild tetap terhubung ke simulasi
        self.app.on_device("Fan")
        self.assertTrue(self.app.home.manager.find("Fan").is_on)

    def test_energy_uses_simulation_values(self) -> None:
        from energy_manager import total_energy_kwh

        self.app.refresh_all()
        expected = f"{total_energy_kwh(self.app.home.manager):.4f} kWh"
        self.assertEqual(self.app.stat["energy"][0].cget("text"), expected)
        self.assertIn("simulasi", self.app.stat["energy"][1].cget("text").lower())


if __name__ == "__main__":
    unittest.main()
