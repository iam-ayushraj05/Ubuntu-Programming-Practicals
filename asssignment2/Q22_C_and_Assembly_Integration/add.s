# Name: Ayush Raj | Registration No: 24E118A41
    .text
    .globl add_asm
    .type  add_asm, @function
add_asm:
    movl    %edi, %eax        # eax = a
    addl    %esi, %eax        # eax = a + b
    ret
    .section .note.GNU-stack,"",@progbits
