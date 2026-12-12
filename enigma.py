"""Simplified three-rotor Enigma I simulator. All ring settings are fixed at A."""
ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
ROTOR_SPECS = {
    "I": ("EKMFLGDQVZNTOWYHXUSPAIBRCJ", "Q"),
    "II": ("AJDKSIRUXBLHWTMCQGZNPYFVOE", "E"),
    "III": ("BDFHJLCPRTXVZNYEIWGAKMUSQO", "V"),
}
REFLECTOR_B = "YRUHQSLDPXNGOKMIEBFZCWVJAT"


def _index(letter):
    if not isinstance(letter, str) or len(letter) != 1 or letter not in ALPHABET:
        raise ValueError("Expected one uppercase letter A-Z")
    return ord(letter) - ord("A")


def _permutation(wiring):
    if not isinstance(wiring, str) or len(wiring) != 26 or set(wiring) != set(ALPHABET):
        raise ValueError("Wiring must be a permutation of A-Z")
    return tuple(_index(ch) for ch in wiring)


class Plugboard:
    def __init__(self, pairs=()):
        if len(pairs) > 10:
            raise ValueError("Plugboard supports at most 10 pairs")
        mapping = list(range(26))
        normalized, used = [], set()
        for pair in pairs:
            if not isinstance(pair, str) or len(pair) != 2:
                raise ValueError("Each plugboard pair must contain two letters")
            pair = pair.upper()
            if any(ch not in ALPHABET for ch in pair):
                raise ValueError("Plugboard pairs must use A-Z letters")
            a, b = _index(pair[0]), _index(pair[1])
            if a == b or a in used or b in used:
                raise ValueError("Plugboard letters must be distinct and unused")
            used.update((a, b))
            mapping[a], mapping[b] = b, a
            normalized.append("".join(sorted(pair)))
        self._mapping = tuple(mapping)
        self._pairs = tuple(sorted(normalized))

    @property
    def pairs(self):
        return self._pairs

    def swap(self, signal):
        if not isinstance(signal, int) or not 0 <= signal < 26:
            raise ValueError("Signal must be an integer from 0 to 25")
        return self._mapping[signal]


class Rotor:
    def __init__(self, name, wiring, notch, position="A"):
        self._name = name
        self._forward = _permutation(wiring)
        reverse = [0] * 26
        for i, output in enumerate(self._forward):
            reverse[output] = i
        self._reverse = tuple(reverse)
        self._notch = _index(notch)
        self._position = 0
        self.position = position

    @property
    def name(self):
        return self._name

    @property
    def position(self):
        return ALPHABET[self._position]

    @position.setter
    def position(self, letter):
        if not isinstance(letter, str) or len(letter) != 1:
            raise ValueError("Expected one uppercase letter A-Z")
        self._position = _index(letter.upper())

    @property
    def at_notch(self):
        return self._position == self._notch

    def advance(self):
        self._position = (self._position + 1) % 26

    def forward(self, signal):
        if not isinstance(signal, int) or not 0 <= signal < 26:
            raise ValueError("Signal must be an integer from 0 to 25")
        offset = self._position
        return (self._forward[(signal + offset) % 26] - offset) % 26

    def backward(self, signal):
        if not isinstance(signal, int) or not 0 <= signal < 26:
            raise ValueError("Signal must be an integer from 0 to 25")
        offset = self._position
        return (self._reverse[(signal + offset) % 26] - offset) % 26


class Reflector:
    def __init__(self, wiring):
        mapping = _permutation(wiring)
        if any(mapping[i] == i or mapping[mapping[i]] != i for i in range(26)):
            raise ValueError("Reflector must pair different contacts reciprocally")
        self._mapping = mapping

    def reflect(self, signal):
        if not isinstance(signal, int) or not 0 <= signal < 26:
            raise ValueError("Signal must be an integer from 0 to 25")
        return self._mapping[signal]


class EnigmaMachine:
    def __init__(self, left, middle, right, reflector, plugboard):
        if len({left.name, middle.name, right.name}) != 3:
            raise ValueError("The three rotors must have distinct names")
        self._left, self._middle, self._right = left, middle, right
        self._reflector, self._plugboard = reflector, plugboard

    @property
    def positions(self):
        return self._left.position + self._middle.position + self._right.position

    def set_positions(self, letters):
        if not isinstance(letters, str) or len(letters) != 3:
            raise ValueError("Starting windows must be three letters")
        letters = letters.upper()
        indices = [_index(ch) for ch in letters]
        self._left.position, self._middle.position, self._right.position = (
            ALPHABET[i] for i in indices
        )

    def _step_rotors(self):
        middle_notch = self._middle.at_notch
        right_notch = self._right.at_notch
        if middle_notch:
            self._left.advance()
        if middle_notch or right_notch:
            self._middle.advance()
        self._right.advance()

    def encipher_letter(self, letter):
        if not isinstance(letter, str) or len(letter) != 1 or letter.upper() not in ALPHABET:
            raise ValueError("Expected one uppercase letter A-Z")
        self._step_rotors()
        signal = self._plugboard.swap(_index(letter.upper()))
        for rotor in (self._right, self._middle, self._left):
            signal = rotor.forward(signal)
        signal = self._reflector.reflect(signal)
        for rotor in (self._left, self._middle, self._right):
            signal = rotor.backward(signal)
        return ALPHABET[self._plugboard.swap(signal)]

    def process_text(self, message):
        output = []
        for ch in message:
            upper = ch.upper()
            if len(upper) == 1 and upper in ALPHABET:
                output.append(self.encipher_letter(upper))
        return "".join(output)


def make_machine(positions="AAA", pairs=(), order=("I", "II", "III")):
    if not isinstance(order, (tuple, list)) or len(order) != 3 or len(set(order)) != 3:
        raise ValueError("Order must specify three distinct rotor names")
    if not isinstance(positions, str) or len(positions) != 3:
        raise ValueError("Starting windows must be three letters")
    positions = positions.upper()
    for ch in positions:
        _index(ch)
    rotors = []
    for name, position in zip(order, positions):
        if name not in ROTOR_SPECS:
            raise ValueError(f"Unknown rotor: {name}")
        wiring, notch = ROTOR_SPECS[name]
        rotors.append(Rotor(name, wiring, notch, position))
    return EnigmaMachine(*rotors, Reflector(REFLECTOR_B), Plugboard(pairs))


def main():
    print("Enigma I text simulator (simplified: all rings fixed at A)")
    positions = input("Starting windows [AAA]: ").strip().upper() or "AAA"
    pairs = input("Plugboard pairs (e.g. AB CD): ").strip().upper().split()
    try:
        machine = make_machine(positions=positions, pairs=pairs)
        message = input("Message: ")
        print("Output:", machine.process_text(message))
        print("Final windows:", machine.positions)
    except ValueError as error:
        print("Invalid configuration:", error)


if __name__ == "__main__":
    main()
