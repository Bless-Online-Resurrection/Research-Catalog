; Bless.exe from Steam build 3910747. Tactics manager vtable RVA 0x490ef20. Addresses in RVA.

; StateTick with Count. Stores state timer at +0xe0 when the state admits it.
0x01d12cc0 mov      qword ptr [rsp + 8], rbx
0x01d12cc5 mov      qword ptr [rsp + 0x10], rsi
0x01d12cca push     rdi
0x01d12ccb sub      rsp, 0x30
0x01d12ccf mov      rax, qword ptr [rcx]
0x01d12cd2 movaps   xmmword ptr [rsp + 0x20], xmm6
0x01d12cd7 mov      edi, edx
0x01d12cd9 movaps   xmm6, xmm2
0x01d12cdc mov      rbx, rcx
0x01d12cdf call     qword ptr [rax + 0x278]
0x01d12ce5 mov      rsi, rax
0x01d12ce8 test     rax, rax
0x01d12ceb je       0x141d12d4d
0x01d12ced cmp      byte ptr [rbx + 0xd4], 2
0x01d12cf4 jne      0x141d12d19
0x01d12cf6 ucomiss  xmm6, dword ptr [rip + 0x247b533]
0x01d12cfd je       0x141d12d4d
0x01d12cff mov      rdx, qword ptr [rbx]
0x01d12d02 movaps   xmm1, xmm6
0x01d12d05 mov      r8b, 3
0x01d12d08 mov      rcx, rbx
0x01d12d0b call     qword ptr [rdx + 0x360]
0x01d12d11 movss    dword ptr [rbx + 0xe0], xmm6
0x01d12d19 test     edi, edi
0x01d12d1b je       0x141d12d4d
0x01d12d1d mov      rax, qword ptr [rsi]
0x01d12d20 mov      edx, edi
0x01d12d22 mov      rcx, rsi
0x01d12d25 call     qword ptr [rax + 0x2f8]
0x01d12d2b cmp      edi, 1
0x01d12d2e jne      0x141d12d4d
0x01d12d30 mov      rax, qword ptr [rbx]
0x01d12d33 mov      rcx, rbx
0x01d12d36 call     qword ptr [rax + 0x278]
0x01d12d3c test     rax, rax
0x01d12d3f je       0x141d12d4d
0x01d12d41 mov      rdx, qword ptr [rax]
0x01d12d44 mov      rcx, rax
0x01d12d47 call     qword ptr [rdx + 0x310]
0x01d12d4d mov      rbx, qword ptr [rsp + 0x40]
0x01d12d52 mov      rsi, qword ptr [rsp + 0x48]
0x01d12d57 movaps   xmm6, xmmword ptr [rsp + 0x20]
0x01d12d5c add      rsp, 0x30
0x01d12d60 pop      rdi
0x01d12d61 ret      

; Natural clear calls slot 0x348. A forced call can bypass the timer guard.
0x01d12f20 mov      qword ptr [rsp + 8], rbx
0x01d12f25 mov      qword ptr [rsp + 0x10], rsi
0x01d12f2a push     rdi
0x01d12f2b sub      rsp, 0x20
0x01d12f2f mov      rax, qword ptr [rcx]
0x01d12f32 mov      esi, edx
0x01d12f34 mov      rbx, rcx
0x01d12f37 call     qword ptr [rax + 0x278]
0x01d12f3d mov      rdi, rax
0x01d12f40 test     rax, rax
0x01d12f43 je       0x141d12f7f
0x01d12f45 mov      r8, qword ptr [rbx]
0x01d12f48 mov      rcx, rbx
0x01d12f4b call     qword ptr [r8 + 0x348]
0x01d12f52 test     eax, eax
0x01d12f54 jne      0x141d12f5a
0x01d12f56 test     esi, esi
0x01d12f58 je       0x141d12f7f
0x01d12f5a xor      eax, eax
0x01d12f5c mov      word ptr [rbx + 0xbc], 0
0x01d12f65 mov      byte ptr [rbx + 0xbe], 0
0x01d12f6c mov      qword ptr [rbx + 0xc0], rax
0x01d12f73 mov      rax, qword ptr [rdi]
0x01d12f76 mov      rcx, rdi
0x01d12f79 call     qword ptr [rax + 0x2e8]
0x01d12f7f mov      rbx, qword ptr [rsp + 0x30]
0x01d12f84 mov      rsi, qword ptr [rsp + 0x38]
0x01d12f89 add      rsp, 0x20
0x01d12f8d pop      rdi
0x01d12f8e ret      

; InputTick setup stores its active timer at +0xe4.
0x01d12fc0 sub      rsp, 0x28
0x01d12fc4 ucomiss  xmm1, dword ptr [rip + 0x247b265]
0x01d12fcb je       0x141d13017
0x01d12fcd mov      word ptr [rcx + 0xbc], 0
0x01d12fd6 mov      byte ptr [rcx + 0xbe], 0
0x01d12fdd xor      eax, eax
0x01d12fdf mov      qword ptr [rcx + 0xc0], rax
0x01d12fe6 mov      dword ptr [rcx + 0xc0], eax
0x01d12fec mov      rax, qword ptr [rcx]
0x01d12fef movss    dword ptr [rcx + 0xc4], xmm1
0x01d12ff7 movss    dword ptr [rcx + 0xe4], xmm1
0x01d12fff xor      edx, edx
0x01d13001 mov      word ptr [rcx + 0xbc], 0x301
0x01d1300a mov      byte ptr [rcx + 0xbe], r8b
0x01d13011 call     qword ptr [rax + 0x338]
0x01d13017 add      rsp, 0x28
0x01d1301b ret      

; Tick updates +0xe0 and +0xe4 separately, clamping to zero.
0x01d17430 push     rbx
0x01d17432 sub      rsp, 0x40
0x01d17436 cmp      byte ptr [rcx + 0xd4], 7
0x01d1743d movaps   xmmword ptr [rsp + 0x30], xmm6
0x01d17442 xorps    xmm6, xmm6
0x01d17445 movaps   xmmword ptr [rsp + 0x20], xmm7
0x01d1744a mov      rbx, rcx
0x01d1744d movaps   xmm7, xmm1
0x01d17450 jne      0x141d1747e
0x01d17452 movss    xmm0, dword ptr [rcx + 0xd8]
0x01d1745a subss    xmm0, xmm7
0x01d1745e comiss   xmm0, xmm6
0x01d17461 jae      0x141d17466
0x01d17463 movaps   xmm0, xmm6
0x01d17466 comiss   xmm0, xmm6
0x01d17469 movss    dword ptr [rcx + 0xd8], xmm0
0x01d17471 ja       0x141d1747e
0x01d17473 mov      rax, qword ptr [rcx]
0x01d17476 xor      edx, edx
0x01d17478 call     qword ptr [rax + 0x280]
0x01d1747e movzx    eax, byte ptr [rbx + 0xd4]
0x01d17485 cmp      al, 2
0x01d17487 je       0x141d17491
0x01d17489 cmp      al, 3
0x01d1748b je       0x141d17491
0x01d1748d cmp      al, 5
0x01d1748f jne      0x141d174ad
0x01d17491 movss    xmm0, dword ptr [rbx + 0xe0]
0x01d17499 subss    xmm0, xmm7
0x01d1749d comiss   xmm0, xmm6
0x01d174a0 jae      0x141d174a5
0x01d174a2 movaps   xmm0, xmm6
0x01d174a5 movss    dword ptr [rbx + 0xe0], xmm0
0x01d174ad movss    xmm0, dword ptr [rbx + 0xe4]
0x01d174b5 comiss   xmm0, xmm6
0x01d174b8 jbe      0x141d174ce
0x01d174ba subss    xmm0, xmm7
0x01d174be comiss   xmm0, xmm6
0x01d174c1 jae      0x141d174c6
0x01d174c3 movaps   xmm0, xmm6
0x01d174c6 movss    dword ptr [rbx + 0xe4], xmm0
0x01d174ce movss    xmm0, dword ptr [rbx + 0xd0]
0x01d174d6 comiss   xmm0, xmm6
0x01d174d9 jbe      0x141d174ef
0x01d174db subss    xmm0, xmm7
0x01d174df comiss   xmm0, xmm6
0x01d174e2 jae      0x141d174e7
0x01d174e4 movaps   xmm0, xmm6
0x01d174e7 movss    dword ptr [rbx + 0xd0], xmm0
0x01d174ef movss    xmm0, dword ptr [rbx + 0xe8]
0x01d174f7 comiss   xmm0, xmm6
0x01d174fa jbe      0x141d17510
0x01d174fc subss    xmm0, xmm7
0x01d17500 comiss   xmm0, xmm6
0x01d17503 jae      0x141d17508
0x01d17505 movaps   xmm0, xmm6
0x01d17508 movss    dword ptr [rbx + 0xe8], xmm0
0x01d17510 movaps   xmm6, xmmword ptr [rsp + 0x30]
0x01d17515 movaps   xmm7, xmmword ptr [rsp + 0x20]
0x01d1751a add      rsp, 0x40
0x01d1751e pop      rbx
0x01d1751f ret      

; Natural reset gate returns false if either +0xe0 or +0xe4 remains positive.
0x01d2f340 push     rbx
0x01d2f342 sub      rsp, 0x30
0x01d2f346 movaps   xmmword ptr [rsp + 0x20], xmm6
0x01d2f34b xorps    xmm6, xmm6
0x01d2f34e mov      rbx, rcx
0x01d2f351 comiss   xmm6, dword ptr [rcx + 0xe0]
0x01d2f358 jb       0x141d2f37e
0x01d2f35a comiss   xmm6, dword ptr [rcx + 0xe4]
0x01d2f361 jb       0x141d2f37e
0x01d2f363 movzx    ecx, byte ptr [rcx + 0xca]
0x01d2f36a movzx    eax, byte ptr [rbx + 0xbe]
0x01d2f371 cmp      cl, al
0x01d2f373 je       0x141d2f38b
0x01d2f375 ucomiss  xmm6, dword ptr [rbx + 0xd8]
0x01d2f37c je       0x141d2f3e4
0x01d2f37e xor      eax, eax
0x01d2f380 movaps   xmm6, xmmword ptr [rsp + 0x20]
0x01d2f385 add      rsp, 0x30
0x01d2f389 pop      rbx
0x01d2f38a ret      
0x01d2f38b cmp      cl, 1
0x01d2f38e jne      0x141d2f3e4
0x01d2f390 cmp      al, cl
0x01d2f392 jne      0x141d2f3e4
0x01d2f394 call     0x14229ceb0
0x01d2f399 test     rax, rax
0x01d2f39c je       0x141d2f3e4
0x01d2f39e mov      edx, dword ptr [rax + 0x9d8]
0x01d2f3a4 cmp      edx, -1
0x01d2f3a7 je       0x141d2f3e4
0x01d2f3a9 mov      r8, qword ptr [rax]
0x01d2f3ac mov      rcx, rax
0x01d2f3af call     qword ptr [r8 + 0xae8]
0x01d2f3b6 lea      rcx, [rip + 0x41cff8b]
0x01d2f3bd mov      edx, eax
0x01d2f3bf call     0x141bdb6e0
0x01d2f3c4 test     rax, rax
0x01d2f3c7 je       0x141d2f3e4
0x01d2f3c9 add      rax, 4
0x01d2f3cd je       0x141d2f3e4
0x01d2f3cf movzx    eax, byte ptr [rax + 0x37]
0x01d2f3d3 cmp      al, 1
0x01d2f3d5 je       0x141d2f3db
0x01d2f3d7 cmp      al, 2
0x01d2f3d9 jne      0x141d2f3e4
0x01d2f3db comiss   xmm6, dword ptr [rbx + 0xd0]
0x01d2f3e2 jb       0x141d2f37e
0x01d2f3e4 mov      eax, 1
0x01d2f3e9 movaps   xmm6, xmmword ptr [rsp + 0x20]
0x01d2f3ee add      rsp, 0x30
0x01d2f3f2 pop      rbx
0x01d2f3f3 ret      
