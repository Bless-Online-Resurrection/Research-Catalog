; Bless.exe Steam 3910747 static disassembly; no execution
; PE SHA256 ad9695b40473bf4f462999f6d9dadb2e6fc129abd24e2a5800e606bc69dba284
; Leaf body RVA 0x22754a0..0x2275508 (exclusive); jump table follows.
; ABlessPC native wrapper dispatches vtable+0xc00.
; Vtable RVA 0x4b1eb40; pointer RVA 0x4b1f740 = 0x1422754a0.
; EDX=CEAttackChanceType byte; R8B=ESkillDamageType; R9D=bAbnormalHit.
00000001422754a0  4180f801                 cmp      r8b, 1
00000001422754a4  750d                     jne      0x1422754b3
00000001422754a6  80fa07                   cmp      dl, 7
00000001422754a9  7405                     je       0x1422754b0
00000001422754ab  80fa06                   cmp      dl, 6
00000001422754ae  7503                     jne      0x1422754b3
00000001422754b0  b010                     mov      al, 0x10
00000001422754b2  c3                       ret      
00000001422754b3  4585c9                   test     r9d, r9d
00000001422754b6  7419                     je       0x1422754d1
00000001422754b8  80fa01                   cmp      dl, 1
00000001422754bb  7503                     jne      0x1422754c0
00000001422754bd  b00e                     mov      al, 0xe
00000001422754bf  c3                       ret      
00000001422754c0  80fa05                   cmp      dl, 5
00000001422754c3  7503                     jne      0x1422754c8
00000001422754c5  b00f                     mov      al, 0xf
00000001422754c7  c3                       ret      
00000001422754c8  80fa06                   cmp      dl, 6
00000001422754cb  0f95c0                   setne    al
00000001422754ce  0408                     add      al, 8
00000001422754d0  c3                       ret      
00000001422754d1  0fb6c2                   movzx    eax, dl
00000001422754d4  ffc8                     dec      eax
00000001422754d6  83f807                   cmp      eax, 7
00000001422754d9  772a                     ja       0x142275505
00000001422754db  488d151eabd8fd           lea      rdx, [rip - 0x22754e2]
00000001422754e2  4898                     cdqe     
00000001422754e4  8b8c8208552702           mov      ecx, dword ptr [rdx + rax*4 + 0x2275508]
00000001422754eb  4803ca                   add      rcx, rdx
00000001422754ee  ffe1                     jmp      rcx
00000001422754f0  32c0                     xor      al, al
00000001422754f2  c3                       ret      
00000001422754f3  b001                     mov      al, 1
00000001422754f5  c3                       ret      
00000001422754f6  b002                     mov      al, 2
00000001422754f8  c3                       ret      
00000001422754f9  b003                     mov      al, 3
00000001422754fb  c3                       ret      
00000001422754fc  b004                     mov      al, 4
00000001422754fe  c3                       ret      
00000001422754ff  b005                     mov      al, 5
0000000142275501  c3                       ret      
0000000142275502  b00a                     mov      al, 0xa
0000000142275504  c3                       ret      
0000000142275505  b006                     mov      al, 6
0000000142275507  c3                       ret      
; Jump table RVA 0x2275508 (index=chance-1):
; 1 -> RVA 0x22754f0
; 2 -> RVA 0x22754f3
; 3 -> RVA 0x22754f6
; 4 -> RVA 0x22754f9
; 5 -> RVA 0x22754fc
; 6 -> RVA 0x22754ff
; 7 -> RVA 0x2275505
; 8 -> RVA 0x2275502
