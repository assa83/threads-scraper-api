// Threads: the latest posts of an account, with likes and replies.
// Usage: node example.mjs zuck
import { ApifyClient } from 'apify-client';

const token = process.env.APIFY_TOKEN;
if (!token) {
    console.error('Set APIFY_TOKEN first: https://console.apify.com/settings/integrations');
    process.exit(1);
}

const users = process.argv.slice(2).length ? process.argv.slice(2) : ['zuck'];
const client = new ApifyClient({ token });
const run = await client.actor('lagenuina_agency/threads-scraper').call({
    mode: 'posts',
    usernames: users,
    maxPosts: 20,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const it of items.filter((i) => !i.error)) console.log(`${it.likeCount} likes  @${it.username}: ${(it.text || '').slice(0, 120)}`);
