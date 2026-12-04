Bless.exe Steam 3910747, .text RVAs. Bounded static disassembly of the skill presentation paths.

02606ab8–02606b49
02606ab8  mov      rbx, qword ptr [rbp - 0x80]                   
02606abc  xor      edx, edx                                      
02606abe  lea      rcx, [rbx + 0x3b0]                            
02606ac5  call     0x25ed610                                     
02606aca  mov      dword ptr [rbp - 0x68], eax                   
02606acd  mov      edx, 1                                        
02606ad2  lea      rcx, [rbx + 0x3b0]                            
02606ad9  call     0x25ed610                                     
02606ade  mov      ebx, eax                                      
02606ae0  mov      rax, qword ptr [rbp - 0x80]                   
02606ae4  mov      ecx, dword ptr [rax + 0x274]                  
02606aea  mov      dword ptr [rbp - 0x64], ecx                   
02606aed  mov      ecx, dword ptr [rax + 0x278]                  
02606af3  mov      dword ptr [rsp + 0x74], ecx                   
02606af7  movss    xmm6, dword ptr [r13 + 0xa4]                  
02606b00  movss    xmm7, dword ptr [r13 + 0xb0]                  
02606b09  movss    xmm8, dword ptr [r13 + 0xa8]                  
02606b12  movss    xmm9, dword ptr [r13 + 0xac]                  
02606b1b  movss    xmm10, dword ptr [r13 + 0xb4]                 
02606b24  mov      ecx, dword ptr [r13 + 0xa0]                   
02606b2b  mov      dword ptr [rbp - 0x50], ecx                   
02606b2e  mov      ecx, dword ptr [r13 + 0x9c]                   
02606b35  mov      dword ptr [rbp - 0x80], ecx                   
02606b38  mov      eax, dword ptr [rax + 0xc0]                   
02606b3e  mov      dword ptr [rsp + 0x78], eax                   
02606b42  mov      r13, qword ptr [rbp - 0x78]                   
02606b46  test     r13, r13                                      

02606b8b–02606bf8
02606b8b  movd     xmm2, ebx                                     
02606b8f  cvtdq2ps xmm2, xmm2                                    
02606b92  mulss    xmm2, xmm7                                    
02606b96  movd     xmm0, dword ptr [rbp - 0x68]                  
02606b9b  cvtdq2ps xmm0, xmm0                                    
02606b9e  mulss    xmm0, xmm6                                    
02606ba2  addss    xmm2, xmm0                                    
02606ba6  movd     xmm1, dword ptr [rbp - 0x64]                  
02606bab  cvtdq2ps xmm1, xmm1                                    
02606bae  mulss    xmm1, xmm8                                    
02606bb3  addss    xmm2, xmm1                                    
02606bb7  movd     xmm0, dword ptr [rsp + 0x74]                  
02606bbd  cvtdq2ps xmm0, xmm0                                    
02606bc0  mulss    xmm0, xmm9                                    
02606bc5  addss    xmm2, xmm0                                    
02606bc9  movd     xmm1, dword ptr [rsp + 0x78]                  
02606bcf  cvtdq2ps xmm1, xmm1                                    
02606bd2  mulss    xmm1, xmm10                                   
02606bd7  addss    xmm2, xmm1                                    
02606bdb  movd     xmm0, dword ptr [rbp - 0x50]                  
02606be0  cvtdq2ps xmm0, xmm0                                    
02606be3  addss    xmm2, xmm0                                    
02606be7  cvttss2si r8d, xmm2                                     
02606bec  lea      rdx, [rip + 0x26df471]                        4ce6064:
02606bf3  lea      rcx, [rsp + 0x40]                             

025ed660–025ed6e8
025ed660  mov      ecx, dword ptr [rax]                          
025ed662  cmp      ecx, 0x14                                     
025ed665  jne      0x25ed66d                                     
025ed667  mov      r8d, dword ptr [rax + 4]                      
025ed66b  jmp      0x25ed68c                                     
025ed66d  cmp      ecx, 0x15                                     
025ed670  jne      0x25ed678                                     
025ed672  mov      r9d, dword ptr [rax + 4]                      
025ed676  jmp      0x25ed68c                                     
025ed678  cmp      ecx, 0x17                                     
025ed67b  jne      0x25ed683                                     
025ed67d  mov      r10d, dword ptr [rax + 4]                     
025ed681  jmp      0x25ed68c                                     
025ed683  cmp      ecx, 0x18                                     
025ed686  jne      0x25ed68c                                     
025ed688  mov      r11d, dword ptr [rax + 4]                     
025ed68c  add      rax, 8                                        
025ed690  dec      rdx                                           
025ed693  jne      0x25ed660                                     
025ed695  lea      eax, [r11 + r10]                              
025ed699  test     r12d, r12d                                    
025ed69c  jne      0x25ed6a2                                     
025ed69e  lea      eax, [r9 + r8]                                
025ed6a2  add      esi, eax                                      
025ed6a4  test     eax, eax                                      
025ed6a6  jle      0x25ed6aa                                     
025ed6a8  inc      edi                                           
025ed6aa  add      rbx, 0x90                                     
025ed6b1  dec      rbp                                           
025ed6b4  jne      0x25ed641                                     
025ed6b6  mov      rbp, qword ptr [rsp + 0x18]                   
025ed6bb  mov      rbx, qword ptr [rsp + 0x10]                   
025ed6c0  test     edi, edi                                      
025ed6c2  jle      0x25ed6d9                                     
025ed6c4  mov      eax, esi                                      
025ed6c6  lea      ecx, [rdi + rdi]                              
025ed6c9  cdq                                                    
025ed6ca  idiv     ecx                                           
025ed6cc  mov      rsi, qword ptr [rsp + 0x20]                   
025ed6d1  mov      rdi, qword ptr [rsp + 0x28]                   
025ed6d6  pop      r12                                           
025ed6d8  ret                                                    
025ed6d9  mov      rsi, qword ptr [rsp + 0x20]                   
025ed6de  mov      rdi, qword ptr [rsp + 0x28]                   
025ed6e3  xor      eax, eax                                      
025ed6e5  pop      r12                                           
025ed6e7  ret                                                    

0292b635–0292b6cb
0292b635  cmp      dword ptr [rdi + 8], 0                        
0292b639  je       0x292b640                                     
0292b63b  mov      rcx, qword ptr [rdi]                          
0292b63e  jmp      0x292b643                                     
0292b640  mov      rcx, r13                                      
0292b643  lea      rdx, [rip + 0x259f5e6]                        4ecac30:$Damage
0292b64a  call     qword ptr [rip + 0xbec500]                    3517b50:
0292b650  test     eax, eax                                      
0292b652  jne      0x292b6e3                                     
0292b658  mov      eax, dword ptr [rsi + 0xc0]                   
0292b65e  mov      edi, 1                                        
0292b663  cmp      eax, edi                                      
0292b665  cmovge   edi, eax                                      
0292b668  movzx    ecx, byte ptr [rsi + 0x3b]                    
0292b66c  test     ecx, ecx                                      
0292b66e  je       0x292b691                                     
0292b670  dec      ecx                                           
0292b672  je       0x292b679                                     
0292b674  xorps    xmm2, xmm2                                    
0292b677  jmp      0x292b6a7                                     
0292b679  mov      rcx, rsi                                      
0292b67c  call     0x28e9060                                     
0292b681  movaps   xmm2, xmm0                                    
0292b684  movd     xmm1, edi                                     
0292b688  cvtdq2ps xmm1, xmm1                                    
0292b68b  mulss    xmm2, xmm1                                    
0292b68f  jmp      0x292b6a7                                     
0292b691  mov      rcx, rsi                                      
0292b694  call     0x28e8ea0                                     
0292b699  movaps   xmm2, xmm0                                    
0292b69c  movd     xmm0, edi                                     
0292b6a0  cvtdq2ps xmm0, xmm0                                    
0292b6a3  mulss    xmm2, xmm0                                    
0292b6a7  cvttss2si r8d, xmm2                                     
0292b6ac  lea      rdx, [rip + 0x258ec51]                        4eba304:
0292b6b3  mov      rcx, rbx                                      
0292b6b6  call     0x4600a0                                      
0292b6bb  mov      dword ptr [rbp + 0x77], 1                     
0292b6c2  mov      rcx, qword ptr [rbp - 0x51]                   
0292b6c6  test     rcx, rcx                                      
0292b6c9  je       0x292b6d1                                     

028e8f20–028e8fdf
028e8f20  mov      dl, 0x16                                      
028e8f22  mov      rcx, rax                                      
028e8f25  call     0x262cde0                                     
028e8f2a  mov      dl, 0x14                                      
028e8f2c  mov      rcx, rsi                                      
028e8f2f  movd     xmm8, eax                                     
028e8f34  cvtdq2ps xmm8, xmm8                                    
028e8f38  call     0x262cde0                                     
028e8f3d  mov      dl, 0x15                                      
028e8f3f  mov      rcx, rsi                                      
028e8f42  movd     xmm9, eax                                     
028e8f47  cvtdq2ps xmm9, xmm9                                    
028e8f4b  call     0x262cde0                                     
028e8f50  movd     xmm10, eax                                    
028e8f55  cvtdq2ps xmm10, xmm10                                  
028e8f59  comiss   xmm8, xmm6                                    
028e8f5d  mov      rax, qword ptr [rbx + 0xd98]                  
028e8f64  mov      rsi, qword ptr [rsp + 0x80]                   
028e8f6c  movd     xmm7, dword ptr [rax + 0x274]                 
028e8f74  cvtdq2ps xmm7, xmm7                                    
028e8f77  jbe      0x28e8f8f                                     
028e8f79  movaps   xmm6, xmm10                                   
028e8f7d  addss    xmm6, xmm9                                    
028e8f82  mulss    xmm6, dword ptr [rip + 0x18a5dde]             418ed68:
028e8f8a  divss    xmm6, xmm8                                    
028e8f8f  mulss    xmm6, dword ptr [rdi + 0xa4]                  
028e8f97  mulss    xmm7, dword ptr [rdi + 0xa8]                  
028e8f9f  movd     xmm1, dword ptr [rdi + 0xa0]                  
028e8fa7  mov      rbx, qword ptr [rsp + 0x88]                   
028e8faf  movaps   xmm8, xmmword ptr [rsp + 0x40]                
028e8fb5  movaps   xmm9, xmmword ptr [rsp + 0x30]                
028e8fbb  cvtdq2ps xmm1, xmm1                                    
028e8fbe  addss    xmm6, xmm7                                    
028e8fc2  movaps   xmm7, xmmword ptr [rsp + 0x50]                
028e8fc7  movaps   xmm10, xmmword ptr [rsp + 0x20]               
028e8fcd  addss    xmm6, xmm1                                    
028e8fd1  movaps   xmm0, xmm6                                    
028e8fd4  movaps   xmm6, xmmword ptr [rsp + 0x60]                
028e8fd9  add      rsp, 0x70                                     
028e8fdd  pop      rdi                                           
028e8fde  ret                                                    

028e9060–028e90c3
028e9060  push     rbx                                           
028e9062  sub      rsp, 0x30                                     
028e9066  movaps   xmmword ptr [rsp + 0x20], xmm6                
028e906b  xorps    xmm6, xmm6                                    
028e906e  mov      rbx, rcx                                      
028e9071  call     0x229ceb0                                     
028e9076  test     rax, rax                                      
028e9079  je       0x28e909e                                     
028e907b  mov      rcx, qword ptr [rax + 0x778]                  
028e9082  call     0x1bc5330                                     
028e9087  test     rax, rax                                      
028e908a  je       0x28e909e                                     
028e908c  mov      rax, qword ptr [rax + 0xd98]                  
028e9093  movd     xmm6, dword ptr [rax + 0x278]                 
028e909b  cvtdq2ps xmm6, xmm6                                    
028e909e  mulss    xmm6, dword ptr [rbx + 0xac]                  
028e90a6  movd     xmm1, dword ptr [rbx + 0xa0]                  
028e90ae  cvtdq2ps xmm1, xmm1                                    
028e90b1  addss    xmm6, xmm1                                    
028e90b5  movaps   xmm0, xmm6                                    
028e90b8  movaps   xmm6, xmmword ptr [rsp + 0x20]                
028e90bd  add      rsp, 0x30                                     
028e90c1  pop      rbx                                           
028e90c2  ret                                                    
