---
title: "OpenAI mcpfs: MCP Filesystem Tools (HN thread reconstruction)"
type: hn-discussion
source: "https://news.ycombinator.com/item?id=50773105"
collected: 2026-12-06
publisher: "HN discussion"
sha256: c0e69ae711f3089d6176113fa7e299eb04608187ef7843c0b6642dd68b92c9b8
---

External source: https://github.com/openai/mcpfs (not fetched this run; README described from HN discussion).

## HN discussion highlights (item 50773105, 129pts)

# HN 50773105 (129 pts) OpenAI mcpfs: MCP Filesystem Tools

[oa335] I perused the readme, but still don't understand the utility of this, could someone please explain?

[solarkraft] Modern AI models are intensely trained to work with file system ergonomics. This is an experiment to see how far they can take this primitive.

[txdv] my guess is it mcps to a virtual filesystem, the agent accesses the functionality by reading files and folders on a virtual file system?

[ramigb] For me personally, this is super exciting because it allows MCP servers for local applications to expose a much larger number of tools without filling the context window upfront. There are already several techniques for reducing the context overhead of large tool libraries, but in my opinion, this is a much cleaner and more elegant architectural approach.

[dofm] It seems that they are suggesting that the MCP “interface”, such as it really exists, would have a FUSE type file system on top, and thus agents who already know how to work with file systems and commands don’t necessarily need new tools to do new tasks. A cheaper form of tool autodiscovery? The thing I don’t really get here is what is the remaining purpose of the MCP protocol in this situation. That is really form-follows-function stuff. Why not cut it out of the loop? Or is this just an intermediate step on the way to doing so?

[sayanarijit] Similar but for OpenAPI: https://github.com/scottvr/apifusefs https://github.com/freyamade/openapi-fs

[kristo] Looks useful for linear. I have a tension between tickets in linear and local docs. Having it all appear local files would help

[gustavus] Long ago when I was first starting in computing I was asking. my mentor about Perl and he remarked that Grep, Sed and Awk were the only real file manipulation tools one needed. Almost 20 years later I still find myself agreeing with him.

[blaaarg123] the whole llm craze basically invalidated the last 30years of UI'ification of programs. Something I'm really happy about.

[tucnak] If you asked me five years ago, I would think of plan9 and consider this amazing, but I really don't see the utility of this when CodeAct exists... Bash semantics are nice, but they are not _that_ nice, not when compared to actual high-level programming languages.

[buremba] Can anybody let me understand why someone should prefer mcpfs instead of codemode approach? mcpfs feels like an obscure implementation and FUSE will cause more latency overhead. Luna/Terra performs better on filesystem but for Sol, it doesn't really make a huge difference as it's clever enough to find the more efficient approach. As we know models are gonna get better over time, isn't abstractions like this lead to less stability?

[mbreese] I didn’t even think of this as something that an agent would use. I thought of this as an easier way for me to manually call/discover MCP tools. The remote protocol is a bit (ahem) difficult to use manually, so a FUSE interface would be nice for me. For an agent? No. They already speak MCP, so it wouldn’t make much sense to me. Am I missing something?

[jauntywundrkind] Let me first say, I don't know! But trying to intuit out a reply: This feels obscure to us, but making everything act like a normal executable on a system flattens, makes interaction consistent. An LLM already knows how to call executables! It can do that via bash tool or codemode very effectively, or both (scripting from within codemode; I have zx in my codemode and it's great!). The ability to pipe data in and out is a well known, clean and concise way to compose. Too few programming languages have great pipe operators, concise short file io and streams standard lib, but in shell these things are very brief and concise. Being available at the shell level is also compostable in other ways. 

[jpollock] This might help with bootstrapping costs on servers with a lot of short lived agents. The mcp docs are cached by the filesystem layer and retrieved once. That would remove the startup, transmit everything over the network cost.