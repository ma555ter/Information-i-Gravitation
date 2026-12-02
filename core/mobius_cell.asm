; ============================================================
; cell !i — mobius_strip, arity=2, phase_parity, mod 4
; System V AMD64 ABI (Linux / macOS), 32-byte cell record
; ============================================================
; Поля ячейки (смещения в структуре):
;   +0  phase          (dword)
;   +4  mod_4          (dword)
;   +8  direction      (dword: 0=unpack, 1=archive)
;   +12 entropy_arrow  (dword: 0=forward, 1=backward)
;   +16 next_unpack    (dword)
;   +20 next_archive   (dword)
;   +24 turns_to_close (dword)
;   +28 closed         (dword: 0=false, 1=true)
; ============================================================

section .data
    global cell_i
    cell_i:
        dd 1        ; +0  phase           = 1
        dd 1        ; +4  mod_4           = 1
        dd 0        ; +8  direction       = unpack
        dd 0        ; +12 entropy_arrow   = forward
        dd 2        ; +16 next_unpack     = 2
        dd 0        ; +20 next_archive    = 0
        dd 3        ; +24 turns_to_close  = 3
        dd 0        ; +28 closed          = false

    PHASE_MASK    equ 3

section .text
    global step_cell

; ------------------------------------------------------------
; step_cell: rdi = указатель на 32-байтную ячейку.
; ecx = phase_parity (0 или 1).
; entropy_arrow инвертируется только при смене витка (ecx == 1).
; Возврат: eax = 1 если цикл закрыт, иначе 0.
; ------------------------------------------------------------
step_cell:
    ; if (closed) return 1;
    cmp  dword [rdi+28], 1
    je   .already_closed

    ; 1. Вычисляем parity в rcx (0 или 1)
    mov  ecx, [rdi+0]
    and  ecx, 1                 ; rcx = phase & 1

    ; 2. Выбираем новую фазу по индексу rcx (0 -> next_unpack, 1 -> next_archive)
    mov  eax, [rdi + rcx*4 + 16]
    mov  [rdi+0], eax           ; обновляем phase

    ; 3. Расчёт mod_4 по текущей entropy_arrow (без ветвлений)
    mov  edx, [rdi+12]          ; edx = текущая entropy_arrow (0 или 1)
    neg  edx                    ; маска: 0x00000000 (forward) или 0xFFFFFFFF (backward)
    xor  eax, edx
    sub  eax, edx               ; при backward: (-phase), при forward: (+phase)
    and  eax, PHASE_MASK        ; mod 4
    mov  [rdi+4], eax           ; обновляем mod_4

    ; 4. Циклическое обновление entropy_arrow только при смене витка (ecx == 1)
    xor  [rdi+12], ecx

    ; 5. Обновляем direction (инверсия чётности: 0->1, 1->0)
    mov  edx, ecx
    xor  edx, 1
    mov  [rdi+8], edx

    ; 6. Декремент turns_to_close
    dec  dword [rdi+24]
    jnz  .not_closed

    mov  dword [rdi+28], 1
    mov  eax, 1
    ret

.not_closed:
    xor  eax, eax
    ret

.already_closed:
    mov  eax, 1
    ret
