"""Parser module for the Hack Assembler."""

A_INSTRUCTION = "A_INSTRUCTION"
C_INSTRUCTION = "C_INSTRUCTION"
L_INSTRUCTION = "L_INSTRUCTION"


class Parser:
    def __init__(self, filepath: str):
        with open(filepath, "r", encoding="utf-8") as f:
            raw_lines = f.readlines()

        self.instructions = []
        for line in raw_lines:
            # Strip comments and whitespace
            cleaned = line.split("//")[0].strip()
            if cleaned:
                self.instructions.append(cleaned)

        self.index = -1
        self.current = ""

    def has_more_lines(self) -> bool:
        return self.index + 1 < len(self.instructions)

    def advance(self) -> None:
        if self.has_more_lines():
            self.index += 1
            self.current = self.instructions[self.index]

    def instruction_type(self) -> str:
        if self.current.startswith("@"):
            return A_INSTRUCTION
        if self.current.startswith("(") and self.current.endswith(")"):
            return L_INSTRUCTION
        return C_INSTRUCTION

    def symbol(self) -> str:
        itype = self.instruction_type()
        if itype == A_INSTRUCTION:
            return self.current[1:].strip()
        if itype == L_INSTRUCTION:
            return self.current[1:-1].strip()
        raise ValueError(f"symbol() called on C-instruction: {self.current}")

    def dest(self) -> str:
        if "=" in self.current:
            return self.current.split("=", 1)[0].strip()
        return "null"

    def comp(self) -> str:
        expr = self.current
        if "=" in expr:
            expr = expr.split("=", 1)[1]
        if ";" in expr:
            expr = expr.split(";", 1)[0]
        return expr.strip()

    def jump(self) -> str:
        if ";" in self.current:
            return self.current.split(";", 1)[1].strip()
        return "null"
