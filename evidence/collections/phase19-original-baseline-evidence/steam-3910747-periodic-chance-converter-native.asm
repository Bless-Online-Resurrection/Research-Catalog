; .pdata FUNCTION RVA 0x22f4410..0x22f44f4; FILE 0x22f3810; requested 0x22f4410; dump end 0x22f44f4
0x1422f4410  4053                     push      rbx
0x1422f4412  55                       push      rbp
0x1422f4413  56                       push      rsi
0x1422f4414  57                       push      rdi
0x1422f4415  4154                     push      r12
0x1422f4417  4883ec20                 sub       rsp, 0x20
0x1422f441b  488b4228                 mov       rax, qword ptr [rdx + 0x28]
0x1422f441f  c644245800               mov       byte ptr [rsp + 0x58], 0
0x1422f4424  488bf1                   mov       rsi, rcx
0x1422f4427  440fb608                 movzx     r9d, byte ptr [rax]
0x1422f442b  488b4a20                 mov       rcx, qword ptr [rdx + 0x20]
0x1422f442f  498be8                   mov       rbp, r8
0x1422f4432  48ffc0                   inc       rax
0x1422f4435  4c8d25d4936903           lea       r12, [rip + 0x36993d4] ; RIP target RVA 0x598d810
0x1422f443c  4c8d442458               lea       r8, [rsp + 0x58]
0x1422f4441  488bda                   mov       rbx, rdx
0x1422f4444  48894228                 mov       qword ptr [rdx + 0x28], rax
0x1422f4448  43ff14cc                 call      qword ptr [r12 + r9*8]
0x1422f444c  488b4328                 mov       rax, qword ptr [rbx + 0x28]
0x1422f4450  c644245000               mov       byte ptr [rsp + 0x50], 0
0x1422f4455  4c8d442450               lea       r8, [rsp + 0x50]
0x1422f445a  0fb608                   movzx     ecx, byte ptr [rax]
0x1422f445d  48ffc0                   inc       rax
0x1422f4460  488bd3                   mov       rdx, rbx
0x1422f4463  48894328                 mov       qword ptr [rbx + 0x28], rax
0x1422f4467  8bc1                     mov       eax, ecx
0x1422f4469  488b4b20                 mov       rcx, qword ptr [rbx + 0x20]
0x1422f446d  41ff14c4                 call      qword ptr [r12 + rax*8]
0x1422f4471  488b4328                 mov       rax, qword ptr [rbx + 0x28]
0x1422f4475  33ff                     xor       edi, edi
0x1422f4477  48ffc0                   inc       rax
0x1422f447a  897c2460                 mov       dword ptr [rsp + 0x60], edi
0x1422f447e  0fb648ff                 movzx     ecx, byte ptr [rax - 1]
0x1422f4482  48894328                 mov       qword ptr [rbx + 0x28], rax
0x1422f4486  8bc1                     mov       eax, ecx
0x1422f4488  488b4b20                 mov       rcx, qword ptr [rbx + 0x20]
0x1422f448c  4c8d442460               lea       r8, [rsp + 0x60]
0x1422f4491  488bd3                   mov       rdx, rbx
0x1422f4494  41ff14c4                 call      qword ptr [r12 + rax*8]
0x1422f4498  397c2460                 cmp       dword ptr [rsp + 0x60], edi
0x1422f449c  400f95c7                 setne     dil
0x1422f44a0  48ff4328                 inc       qword ptr [rbx + 0x28]
0x1422f44a4  488b4328                 mov       rax, qword ptr [rbx + 0x28]
0x1422f44a8  897c2460                 mov       dword ptr [rsp + 0x60], edi
0x1422f44ac  803841                   cmp       byte ptr [rax], 0x41
0x1422f44af  751b                     jne       0x1422f44cc
0x1422f44b1  488b4b20                 mov       rcx, qword ptr [rbx + 0x20]
0x1422f44b5  48ffc0                   inc       rax
0x1422f44b8  4533c0                   xor       r8d, r8d
0x1422f44bb  488bd3                   mov       rdx, rbx
0x1422f44be  48894328                 mov       qword ptr [rbx + 0x28], rax
0x1422f44c2  ff1550956903             call      qword ptr [rip + 0x3699550] ; RIP target RVA 0x598da18
0x1422f44c8  8b7c2460                 mov       edi, dword ptr [rsp + 0x60]
0x1422f44cc  488b06                   mov       rax, qword ptr [rsi]
0x1422f44cf  440fb6442450             movzx     r8d, byte ptr [rsp + 0x50]
0x1422f44d5  0fb6542458               movzx     edx, byte ptr [rsp + 0x58]
0x1422f44da  448bcf                   mov       r9d, edi
0x1422f44dd  488bce                   mov       rcx, rsi
0x1422f44e0  ff90000c0000             call      qword ptr [rax + 0xc00]
0x1422f44e6  884500                   mov       byte ptr [rbp], al
0x1422f44e9  4883c420                 add       rsp, 0x20
0x1422f44ed  415c                     pop       r12
0x1422f44ef  5f                       pop       rdi
0x1422f44f0  5e                       pop       rsi
0x1422f44f1  5d                       pop       rbp
0x1422f44f2  5b                       pop       rbx
0x1422f44f3  c3                       ret       
