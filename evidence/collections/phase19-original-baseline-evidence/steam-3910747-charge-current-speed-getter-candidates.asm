; Static disassembly only, no target execution.
; Exact GetCurrentForwardSpeed/GetCurrentBackwardSpeed script wrappers.
; Candidate implementations at their virtual slots, class identity not resolved.
; RVA 0x231b300..0x231b34f exclusive
000000014231b300 48895c2408               mov      qword ptr [rsp + 8], rbx
000000014231b305 57                       push     rdi
000000014231b306 4883ec20                 sub      rsp, 0x20
000000014231b30a 48ff4228                 inc      qword ptr [rdx + 0x28]
000000014231b30e 488b4228                 mov      rax, qword ptr [rdx + 0x28]
000000014231b312 498bf8                   mov      rdi, r8
000000014231b315 803841                   cmp      byte ptr [rax], 0x41
000000014231b318 4c8bca                   mov      r9, rdx
000000014231b31b 488bd9                   mov      rbx, rcx
000000014231b31e 7514                     jne      0x14231b334
000000014231b320 488b4a20                 mov      rcx, qword ptr [rdx + 0x20]
000000014231b324 48ffc0                   inc      rax
000000014231b327 4533c0                   xor      r8d, r8d
000000014231b32a 48894228                 mov      qword ptr [rdx + 0x28], rax
000000014231b32e ff15e4266703             call     qword ptr [rip + 0x36726e4]
000000014231b334 488b03                   mov      rax, qword ptr [rbx]
000000014231b337 488bcb                   mov      rcx, rbx
000000014231b33a ff90f80d0000             call     qword ptr [rax + 0xdf8]
000000014231b340 488b5c2430               mov      rbx, qword ptr [rsp + 0x30]
000000014231b345 f30f1107                 movss    dword ptr [rdi], xmm0
000000014231b349 4883c420                 add      rsp, 0x20
000000014231b34d 5f                       pop      rdi
000000014231b34e c3                       ret      
; RVA 0x231b350..0x231b39f exclusive
000000014231b350 48895c2408               mov      qword ptr [rsp + 8], rbx
000000014231b355 57                       push     rdi
000000014231b356 4883ec20                 sub      rsp, 0x20
000000014231b35a 48ff4228                 inc      qword ptr [rdx + 0x28]
000000014231b35e 488b4228                 mov      rax, qword ptr [rdx + 0x28]
000000014231b362 498bf8                   mov      rdi, r8
000000014231b365 803841                   cmp      byte ptr [rax], 0x41
000000014231b368 4c8bca                   mov      r9, rdx
000000014231b36b 488bd9                   mov      rbx, rcx
000000014231b36e 7514                     jne      0x14231b384
000000014231b370 488b4a20                 mov      rcx, qword ptr [rdx + 0x20]
000000014231b374 48ffc0                   inc      rax
000000014231b377 4533c0                   xor      r8d, r8d
000000014231b37a 48894228                 mov      qword ptr [rdx + 0x28], rax
000000014231b37e ff1594266703             call     qword ptr [rip + 0x3672694]
000000014231b384 488b03                   mov      rax, qword ptr [rbx]
000000014231b387 488bcb                   mov      rcx, rbx
000000014231b38a ff90000e0000             call     qword ptr [rax + 0xe00]
000000014231b390 488b5c2430               mov      rbx, qword ptr [rsp + 0x30]
000000014231b395 f30f1107                 movss    dword ptr [rdi], xmm0
000000014231b399 4883c420                 add      rsp, 0x20
000000014231b39d 5f                       pop      rdi
000000014231b39e c3                       ret      
; RVA 0x237f730..0x237f7a6 exclusive
000000014237f730 0fb681c0000000           movzx    eax, byte ptr [rcx + 0xc0]
000000014237f737 3c04                     cmp      al, 4
000000014237f739 7510                     jne      0x14237f74b
000000014237f73b 488b8104060000           mov      rax, qword ptr [rcx + 0x604]
000000014237f742 f30f108004010000         movss    xmm0, dword ptr [rax + 0x104]
000000014237f74a c3                       ret      
000000014237f74b 3c03                     cmp      al, 3
000000014237f74d 7510                     jne      0x14237f75f
000000014237f74f 488b8104060000           mov      rax, qword ptr [rcx + 0x604]
000000014237f756 f30f1080fc000000         movss    xmm0, dword ptr [rax + 0xfc]
000000014237f75e c3                       ret      
000000014237f75f 0fb68190060000           movzx    eax, byte ptr [rcx + 0x690]
000000014237f766 3c01                     cmp      al, 1
000000014237f768 7510                     jne      0x14237f77a
000000014237f76a 488b8104060000           mov      rax, qword ptr [rcx + 0x604]
000000014237f771 f30f1080f0000000         movss    xmm0, dword ptr [rax + 0xf0]
000000014237f779 c3                       ret      
000000014237f77a 3c03                     cmp      al, 3
000000014237f77c 7510                     jne      0x14237f78e
000000014237f77e 488b8104060000           mov      rax, qword ptr [rcx + 0x604]
000000014237f785 f30f1080f8000000         movss    xmm0, dword ptr [rax + 0xf8]
000000014237f78d c3                       ret      
000000014237f78e 3c02                     cmp      al, 2
000000014237f790 7510                     jne      0x14237f7a2
000000014237f792 488b8104060000           mov      rax, qword ptr [rcx + 0x604]
000000014237f799 f30f1080e8000000         movss    xmm0, dword ptr [rax + 0xe8]
000000014237f7a1 c3                       ret      
000000014237f7a2 0f57c0                   xorps    xmm0, xmm0
000000014237f7a5 c3                       ret      
; RVA 0x237f7b0..0x237f826 exclusive
000000014237f7b0 0fb681c0000000           movzx    eax, byte ptr [rcx + 0xc0]
000000014237f7b7 3c04                     cmp      al, 4
000000014237f7b9 7510                     jne      0x14237f7cb
000000014237f7bb 488b8104060000           mov      rax, qword ptr [rcx + 0x604]
000000014237f7c2 f30f108008010000         movss    xmm0, dword ptr [rax + 0x108]
000000014237f7ca c3                       ret      
000000014237f7cb 3c03                     cmp      al, 3
000000014237f7cd 7510                     jne      0x14237f7df
000000014237f7cf 488b8104060000           mov      rax, qword ptr [rcx + 0x604]
000000014237f7d6 f30f108000010000         movss    xmm0, dword ptr [rax + 0x100]
000000014237f7de c3                       ret      
000000014237f7df 0fb68190060000           movzx    eax, byte ptr [rcx + 0x690]
000000014237f7e6 3c01                     cmp      al, 1
000000014237f7e8 7510                     jne      0x14237f7fa
000000014237f7ea 488b8104060000           mov      rax, qword ptr [rcx + 0x604]
000000014237f7f1 f30f1080f4000000         movss    xmm0, dword ptr [rax + 0xf4]
000000014237f7f9 c3                       ret      
000000014237f7fa 3c03                     cmp      al, 3
000000014237f7fc 7510                     jne      0x14237f80e
000000014237f7fe 488b8104060000           mov      rax, qword ptr [rcx + 0x604]
000000014237f805 f30f1080f8000000         movss    xmm0, dword ptr [rax + 0xf8]
000000014237f80d c3                       ret      
000000014237f80e 3c02                     cmp      al, 2
000000014237f810 7510                     jne      0x14237f822
000000014237f812 488b8104060000           mov      rax, qword ptr [rcx + 0x604]
000000014237f819 f30f1080ec000000         movss    xmm0, dword ptr [rax + 0xec]
000000014237f821 c3                       ret      
000000014237f822 0f57c0                   xorps    xmm0, xmm0
000000014237f825 c3                       ret      
