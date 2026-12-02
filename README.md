# Threads API without login – working examples in Python, JavaScript and n8n

Get **Threads posts** as clean JSON: search public posts by **keyword or hashtag** far beyond the first page, read **every post of an account** with likes, replies, reposts and quotes, fetch **profiles** (followers, bio, links) or a post with its replies. Date filters and a **monitor mode** that returns **only the posts published since your last run**. No Meta developer account, no login, no cookies.

Powered by the [threads-scraper](https://apify.com/lagenuina_agency/threads-scraper) actor on Apify. Independent tool, not affiliated with Meta or Threads: it reads the public pages anyone can see on threads.com.

## Pricing

Pay per result, platform usage included, no start fee, error rows free. A post and a profile cost the same.

| Apify plan | Per 1,000 results |
|---|---|
| Free | $1.60 |
| Bronze | $1.40 |
| Silver | $1.20 |
| Gold and above | $1.00 |

The free Apify plan includes $5 of monthly credit, enough for thousands of posts.

## Quickstart

1. Create a free Apify account and copy your API token from [Settings → Integrations](https://console.apify.com/settings/integrations).
2. Put it in an environment variable (never in code): `export APIFY_TOKEN=your_token`
3. Run the example:

```bash
pip install -r python/requirements.txt
python python/example.py search "coffee" --max 100     # posts by keyword
python python/example.py posts zuck --max 50           # posts of an account
python python/example.py search "yourbrand" --only-new # monitor: only new posts
```

JavaScript: `cd js && npm install && node example.mjs zuck`

## Python (`pip install "apify-client<2"`)

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("lagenuina_agency/threads-scraper").call(run_input={
    "mode": "search",
    "keywords": ["coffee"],
    "maxPosts": 100,
})
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item["likeCount"], item["username"], item["text"])
```

## n8n

Import [`n8n/workflow.json`](n8n/workflow.json): an hourly schedule that runs the actor in monitor mode (`onlyNew: true`) and posts one line per new Threads post to Slack.

## AI agents (MCP)

Add the actor to any MCP client through `https://mcp.apify.com?tools=lagenuina_agency/threads-scraper`, or use it from LangChain / CrewAI with the Apify integrations.

## Limits

Public data only: no private accounts, no login-only content. Search returns what Threads shows publicly; the actor splits date windows to go beyond the first page, but it cannot see everything. See the [actor page](https://apify.com/lagenuina_agency/threads-scraper) for all input options.

MIT licensed.
