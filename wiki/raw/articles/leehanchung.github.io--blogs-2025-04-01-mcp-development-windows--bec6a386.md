---
title: "Pro Tips: Model Context Protocol developement on Windows"
url: "https://leehanchung.github.io/blogs/2025/04/01/mcp-development-windows/"
fetched_at: 2026-12-14T10:10:48.821954+00:00
source: "Han, Not Solo"
tags: [blog, raw]
---

# Pro Tips: Model Context Protocol developement on Windows

Source: https://leehanchung.github.io/blogs/2025/04/01/mcp-development-windows/

2025-04-02T04:04:09.051Z [info] [bing-search-mcp] Initializing server...
2025-04-02T04:04:09.074Z [info] [bing-search-mcp] Server started and connected successfully
2025-04-02T04:04:09.078Z [info] [bing-search-mcp] Message from client: {"method":"initialize","params":{"protocolVersion":"2024-11-05","capabilities":{},"clientInfo":{"name":"claude-ai","version":"0.1.0"}},"jsonrpc":"2.0","id":0}
2025-04-02T04:04:09.571Z [info] [bing-search-mcp] Message from server: {"jsonrpc":"2.0","id":0,"result":{"protocolVersion":"2024-11-05","capabilities":{"experimental":{},"prompts":{"listChanged":false},"resources":{"subscribe":false,"listChanged":false},"tools":{"listChanged":false}},"serverInfo":{"name":"bing-search","version":"1.6.0"}}}
2025-04-02T04:04:09.642Z [info] [bing-search-mcp] Message from client: {"method":"notifications/initialized","jsonrpc":"2.0"}
2025-04-02T04:04:09.645Z [info] [bing-search-mcp] Message from client: {"method":"tools/list","params":{},"jsonrpc":"2.0","id":1}
2025-04-02T04:04:09.651Z [info] [bing-search-mcp] Message from server: {"jsonrpc":"2.0","id":1,"result":{"tools":[{"name":"bing_web_search","description":"Performs a web search using the Bing Search API for general information\n    and websites.\n\n    Args:\n        query: Search query (required)\n        count: Number of results (1-50, default 10)\n        offset: Pagination offset (default 0)\n        market: Market code like en-US, en-GB, etc.\n    ","inputSchema":{"properties":{"query":{"title":"Query","type":"string"},"count":{"default":10,"title":"Count","type":"integer"},"offset":{"default":0,"title":"Offset","type":"integer"},"market":{"default":"en-US","title":"Market","type":"string"}},"required":["query"],"title":"bing_web_searchArguments","type":"object"}},{"name":"bing_news_search","description":"Searches for news articles using Bing News Search API for current\n    events and timely information.\n\n    Args:\n        query: News search query (required)\n        count: Number of results (1-50, default 10)\n        market: Market code like en-US, en-GB, etc.\n        freshness: Time period of news (Day, Week, Month)\n    ","inputSchema":{"properties":{"query":{"title":"Query","type":"string"},"count":{"default":10,"title":"Count","type":"integer"},"market":{"default":"en-US","title":"Market","type":"string"},"freshness":{"default":"Day","title":"Freshness","type":"string"}},"required":["query"],"title":"bing_news_searchArguments","type":"object"}},{"name":"bing_image_search","description":"Searches for images using Bing Image Search API for visual content.\n\n    Args:\n        query: Image search query (required)\n        count: Number of results (1-50, default 10)\n        market: Market code like en-US, en-GB, etc.\n    ","inputSchema":{"properties":{"query":{"title":"Query","type":"string"},"count":{"default":10,"title":"Count","type":"integer"},"market":{"default":"en-US","title":"Market","type":"string"}},"required":["query"],"title":"bing_image_searchArguments","type":"object"}}]}}
