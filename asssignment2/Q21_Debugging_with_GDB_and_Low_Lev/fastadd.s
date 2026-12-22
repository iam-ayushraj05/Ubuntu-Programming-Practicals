# Name: Ayush Raj | Registration No: 24E118A41
    .text
    .globl fast_add
    .type  fast_add, @function
fast_add:
    movl    %edi, %eax        # eax = first argument
    addl    %esi, %eax        # eax = eax + second argument
    ret                       # result is returned in eax
    .section .note.GNU-stack,"",@progbits
