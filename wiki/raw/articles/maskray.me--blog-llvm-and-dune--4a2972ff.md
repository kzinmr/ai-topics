---
title: "MaskRay • LLVM and Dune"
url: "https://maskray.me/blog/llvm-and-dune"
fetched_at: 2026-12-26T10:00:31.427312+00:00
source: "Fangrui Song (MaskRay)"
tags: [blog, raw]
---

# MaskRay • LLVM and Dune

Source: https://maskray.me/blog/llvm-and-dune

I recently watched
Dune: Part Three
, and it made me think of LLVM. (No spoilers for the film, but I do mention plot points from the later books.)
中文版
LLVM is more than twenty years old. Many incremental improvements are still worth making, but they can't solve the fundamental problems, such as performance: some modules need to be rewritten.
Coding agents have made writing code extremely cheap. This is true in my own experience: I
rewrote the ELF linker
(out-of-tree), and it runs much faster. With ld.lld and a test suite to check the output against, the code doesn't have to be read line by line.
Most of LLVM has no such reference to check against. The only safeguard is people who understand the code. A rewrite always brings a batch of miscompiles, which is not frightening in itself: in the past, after a period of fixing, the code would stabilize, because someone understood it and each fix meant one bug fewer. Code that nobody has read is different. The fix may well be another patch nobody understands, and the process may never converge. A miscompile might not surface until months later, in someone else's product.
Once code is cheap, what's expensive is judgment.
In
Dune
, the Navigators rely on spice to foresee the dangers along their route; without spice, the ships dare not fly. LLVM's spice is the judgment of the few people who really know the field: whether a patch will cause trouble months from now, whether it is good or bad for the project as a whole, only they can tell.
In many areas, patches don't actually lack reviewers: at many companies, their own people write them, their own people approve them, and their own people merge them. What's lacking is people who review on behalf of the whole project. Being useful to your own product and making LLVM better are two different things.
Spice comes from sandworms, and a sandworm takes many years to grow. So do reviewers: you write patches, get reviewed, and come to know a module inside out, which for some modules takes years. The Fremen dream of turning Arrakis green, but water is poison to the sandworms. Cheap code is that water: if a newcomer's patch came from an agent, the review comments are no longer teaching a person.
The books have synthetic spice too: the Tleilaxu learn to mass-produce it, and Arrakis is no longer indispensable. Having agents do the reviewing may be LLVM's synthetic spice. It can catch plenty of mistakes; the real consequence is that there is even less reason for anyone to raise sandworms. Maintainers grow out of reviewers: when this generation steps down, no one will take over, and no one will be qualified to say the agent is wrong.
The Bene Gesserit did not rely on synthetic spice alone. They carried off the last sandworm, and for its sake turned their own lush green planet into a desert.
The Scattering
The backdrop of Herbert's later books is the Scattering: humanity disperses in all directions, and there is no longer a center to depend on. LLVM may be heading the same way. The companies already write, approve, and merge their own patches; one step further, and each maintains its own implementation, sharing only file formats and tests, and perhaps not even the IR.
Those without a House won't necessarily be left with no one to look after them: distributions can pick a House, small languages can maintain their own branches, and hobbyists will take over the obscure architectures. It's just that today, when one miscompile is fixed, everyone benefits; after the Scattering, the same bug has to be fixed many times over.
Conversely, if a rewrite that nobody has read through, and that has no reference to check against, is merged upstream today, everyone is hit at once; after the Scattering, it harms only one House. In the books, the Scattering is exactly this kind of insurance. Whether it's worth it, I can't say.
But this insurance doesn't come for free. The books call the road to it the "Golden Path": Leto II rules for three and a half thousand years, keeping his grip on the spice and suppressing travel, so that humanity will never again tie its fate to a single center. After his death the spice supply is cut off, famine follows, and humanity scatters. The famine was part of his plan.
If LLVM has a Golden Path, it won't be preserving a unified upstream. It will be using the time while LLVM is still the center to move what is shared out of a single implementation and into contracts: IR semantics, file formats, tests not tied to any particular implementation, verification tools. That way, after the Scattering, the various implementations can still be checked against one another. Tests and verification tools are something one person can start on; a specification needs everyone's acceptance, but someone has to write it first.
Leto could do all this because he could hold people back: for three and a half thousand years no one could leave, and he let go only once he was ready. LLVM can't hold anyone back. No one can tell the Great Houses, "If you touch the common parts, approval by your own people doesn't count." And if someone did say it, they would simply turn and walk away.
When that day comes, each House will be holding a body of code that nobody has read through, with no way to check one against another.
中文版
最近看了《沙丘3》，想到了 LLVM。（不涉及电影剧透，但会提到原著后几部的情节。）
LLVM 已经二十多岁了。很多增量改进仍然值得做，但解决不了根本问题（如性能）：有些模块需要重写。
coding agent 让写代码变得极其便宜。确实如此：我
重写了 ELF linker
(out-of-tree)，运行快了很多——有 ld.lld 和测试集对照输出，代码不必逐行去读。
LLVM 的大部分代码没有这样的对照物，能把关的只有读懂代码的人。重写总会带来一批误编译，这本身不可怕：以往修上一段时间，代码就稳定下来，因为总有人懂它，修一处少一处。没人读过的代码不是这样。修复很可能是又一个没人看得懂的补丁，也未必会收敛。一次误编译可能几个月后才在别人的产品里暴露。
代码便宜之后，贵的是判断。
《沙丘》里，领航员靠香料预见航路上的危险，没有香料，船就不敢开。LLVM 的香料是少数懂行的人的判断：一个补丁会不会在几个月后出事，对整个项目是好是坏，只有他们看得出来。
很多领域的补丁其实不缺人看：很多公司自己人写，自己人批，自己人合。缺的是替整个项目看的人。对自家产品有用，和让 LLVM 变好，是两回事。
香料来自沙虫，沙虫要多年才能长成。审阅者也一样：写补丁，被人审，吃透一个模块，有些模块需要几年的积累。弗雷曼人梦想让厄拉科斯变绿，可水对沙虫是毒药。廉价的代码就是这样的水：新人的补丁若出自智能体，审阅意见教会的就不再是一个人。
书里也有人造香料：特莱拉人学会量产，厄拉科斯不再不可或缺。让智能体来审阅，也许就是 LLVM 的人造香料。它能挑出不少错，真正的后果是更没人有理由养沙虫。维护者是从审阅者里长出来的：这一代人退下去，没人接手，也没人有资格说智能体错了。
姐妹会没有只靠人造香料。她们带走最后一条沙虫，为此把自己青翠的星球变成了沙漠。
大离散
赫伯特后面几部书的背景是大离散：人类四散而去，再没有一个可以依赖的中心。LLVM 也许正往这个方向走。各家已经自己写、自己批、自己合；再往前，就是各自维护一份实现，只共享文件格式和测试，IR 都未必。
没有家族的人未必没人管：发行版可以挑一家，小语言可以自己维护分支，冷门架构会有爱好者接手。只是今天修好一处误编译，所有人受益；散开之后，同一个错误要修很多遍。
反过来，今天一个没人读懂、也没有对照物的重写合进上游，所有人一起中招；散开之后只祸害一家。书里，大离散正是这样一份保险。值不值得，我说不好。
但这份保险不是白来的。书里管通往它的路叫“黄金之路”：雷托二世统治三千五百年，攥住香料，压住远行，为的是人类再也不把命系在一个中心上。他死后香料断供，随后是饥荒，人类四散。饥荒在他的计划之内。
LLVM 若有黄金之路，不会是保住统一的上游，而是趁它还是中心，把共享的东西从一份实现挪到契约上：IR 语义、文件格式、不依附具体实现的测试、验证工具。这样散开之后，各家的实现还能彼此对照。测试和验证工具，一个人就能动手；规范要大家认，但总得有人先写。
雷托能做到这些，是因为他拦得住人：三千五百年里谁也走不了，准备好了他才放手。LLVM 拦不住。没人能对大家族说“动到公共部分，自己人批不算”；真说了，人家转身就走。
到那时，每家手里是一份没人读懂的代码，彼此也没法对照。
