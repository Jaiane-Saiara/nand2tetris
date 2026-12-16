"""HackAssembler: translates a .asm file into a .hack binary file.

Usage:
    python3 HackAssembler.py Prog.asm
"""

import os
import sys
from Parser import Parser, A_INSTRUCTION, C_INSTRUCTION, L_INSTRUCTION
import Code
from SymbolTable import SymbolTable


def assemble(asm_path: str) -> str:
    symbol_table = SymbolTable()

    # First pass: record label symbols (XXX) with ROM instruction addresses
    first_pass = Parser(asm_path)
    rom_address = 0
    while first_pass.has_more_lines():
        first_pass.advance()
        itype = first_pass.instruction_type()
        if itype == L_INSTRUCTION:
            symbol_table.add_entry(first_pass.symbol(), rom_address)
        else:
            rom_address += 1

    # Second pass: translate instructions and allocate variables starting at RAM[16]
    second_pass = Parser(asm_path)
    next_ram_address = 16
    output_lines = []

    while second_pass.has_more_lines():
        second_pass.advance()
        itype = second_pass.instruction_type()

        if itype == A_INSTRUCTION:
            sym = second_pass.symbol()
            if sym.isdigit():
                value = int(sym)
            else:
                if not symbol_table.contains(sym):
                    symbol_table.add_entry(sym, next_ram_address)
                    next_ram_address += 1
                value = symbol_table.get_address(sym)
            output_lines.append(f"0{value:015b}")

        elif itype == C_INSTRUCTION:
            c_bits = Code.comp(second_pass.comp())
            d_bits = Code.dest(second_pass.dest())
            j_bits = Code.jump(second_pass.jump())
            output_lines.append(f"111{c_bits}{d_bits}{j_bits}")

    base, _ = os.path.splitext(asm_path)
    hack_path = f"{base}.hack"
    with open(hack_path, "w", encoding="utf-8") as f:
        f.write("\n".join(output_lines) + ("\n" if output_lines else ""))

    return hack_path


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 HackAssembler.py <Prog.asm>")
        sys.exit(1)
    out_file = assemble(sys.argv[1])
    print(f"Assembled -> {out_file}")
