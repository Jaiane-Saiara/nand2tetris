// Multiplies R0 and R1 and stores the result in R2.
// (R0, R1, R2 refer to RAM[0], RAM[1], and RAM[2], respectively.)
// Assumes R0 >= 0, R1 >= 0, and R0 * R1 < 32768.

    @R2
    M=0         // R2 = 0

    @R1
    D=M
    @END
    D;JEQ       // If R1 == 0, jump to END

    @n
    M=D         // n = R1 (loop counter)

(LOOP)
    @R0
    D=M
    @R2
    M=D+M       // R2 = R2 + R0

    @n
    M=M-1       // n = n - 1
    D=M
    @LOOP
    D;JGT       // If n > 0, repeat LOOP

(END)
    @END
    0;JMP       // Infinite loop
