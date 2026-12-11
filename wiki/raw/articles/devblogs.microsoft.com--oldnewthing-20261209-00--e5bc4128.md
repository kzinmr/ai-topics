---
title: "Why was the undefined opcode fault defined as a fault rather than a trap?"
url: "https://devblogs.microsoft.com/oldnewthing/20261209-00/?p=112940/"
fetched_at: 2026-12-11T10:00:31.315890+00:00
source: "devblogs.microsoft.com/oldnewthing"
tags: [blog, raw]
---

# Why was the undefined opcode fault defined as a fault rather than a trap?

Source: https://devblogs.microsoft.com/oldnewthing/20261209-00/?p=112940/

Some time ago, I discussed
the difference between faults and traps
. The undefined opcode exception is a fault, whereas software interrupts are traps. As a result, you cannot use an
int 6
instruction as your undefined opcode.
But if we had a time machine, could we solve this problem in the architecture by defining that undefined opcodes are a trap rather than a fault? After all, if you want to terminate the process, you don’t care what is in the exception frame. If you want to emulate the instruction, well, you want to resume execution at the next instruction anyway, so we saved you the trouble of incrementing the instruction pointer.
The problem is that the x86 is a variable-instruction-length processor. For the address of the next instruction to be reported in the exception frame, the CPU would have to kow how many bytes long the faulting instruction is. But it doesn’t know the length of the instruction because
by definition
it’s not a valid instruction. The CPU doesn’t know how many bytes long that instruction will be when it is defined by some future revision to the architecture. And therefore, it doesn’t know where the “next instruction” is.
Bonus chatter
: Indeed, we saw this when we looked at
the evolution of the
ud3
instruction from
ud0
and
ud1
. The old
ud0
and
ud1
were unofficial instructions that raised the undefined opcode fault, but different editions of the processors disagreed on how many bytes long the invalid instruction actually was.
