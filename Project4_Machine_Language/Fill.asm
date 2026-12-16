// Runs an infinite loop that listens to the keyboard input.
// When a key is pressed (any key), the program blackens the screen,
// i.e. writes "black" in every pixel.
// When no key is pressed, the program clears the screen,
// i.e. writes "white" in every pixel.

(LOOP)
    @SCREEN
    D=A
    @addr
    M=D         // addr = 16384 (base address of SCREEN)

    @KBD
    D=M
    @BLACK
    D;JGT       // If KBD > 0 (key pressed), jump to BLACK

    @color
    M=0         // color = 0 (white)
    @FILL
    0;JMP

(BLACK)
    @color
    M=-1        // color = -1 (1111111111111111, black)

(FILL)
    @color
    D=M
    @addr
    A=M
    M=D         // RAM[addr] = color

    @addr
    M=M+1       // addr = addr + 1
    D=M

    @KBD
    D=D-A       // KBD (24576) is immediately after the 8K SCREEN map
    @FILL
    D;JLT       // If addr < 24576, continue filling

    @LOOP
    0;JMP       // Return to keyboard polling loop
