import unittest
from enigma import ALPHABET, Plugboard, Rotor, Reflector, REFLECTOR_B, ROTOR_SPECS, make_machine


class TestEnigmaStudent(unittest.TestCase):
    def test_plugboard_rejects_overlap(self):
        with self.assertRaises(ValueError):
            Plugboard(("AB", "BC"))

    def test_plugboard_rejects_self_pair(self):
        with self.assertRaises(ValueError):
            Plugboard(("AA",))

    def test_rotor_position_validation(self):
        rotor = Rotor("I", ROTOR_SPECS["I"][0], "Q")
        with self.assertRaises(ValueError):
            rotor.position = "?"

    def test_rotor_wraps(self):
        rotor = Rotor("I", ROTOR_SPECS["I"][0], "Q", "Z")
        rotor.advance()
        self.assertEqual(rotor.position, "A")

    def test_forward_backward_inverse(self):
        rotor = Rotor("I", ROTOR_SPECS["I"][0], "Q", "D")
        for value in range(26):
            self.assertEqual(rotor.backward(rotor.forward(value)), value)

    def test_reflector_rejects_identity(self):
        with self.assertRaises(ValueError):
            Reflector(ALPHABET)

    def test_nonletters_do_not_step(self):
        machine = make_machine()
        self.assertEqual(machine.process_text(" 123!?"), "")
        self.assertEqual(machine.positions, "AAA")

    def test_double_step(self):
        machine = make_machine(positions="ADU")
        expected = ("ADV", "AEW", "BFX")
        for position in expected:
            machine.encipher_letter("A")
            self.assertEqual(machine.positions, position)

    def test_round_trip(self):
        settings = dict(positions="MCK", pairs=("AB", "CD", "EF"))
        plain = "ATTACK AT DAWN"
        cipher = make_machine(**settings).process_text(plain)
        recovered = make_machine(**settings).process_text(cipher)
        self.assertEqual(recovered, "ATTACKATDAWN")


if __name__ == "__main__":
    unittest.main()
