"""Check the built GEO / AI-search files in site/."""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, 'site')
REQUIRED_BOTS = (
    'Googlebot', 'Bingbot', 'OAI-SearchBot', 'GPTBot', 'ChatGPT-User', 'PerplexityBot',
    'ClaudeBot', 'Claude-SearchBot', 'Google-Extended', 'Applebot', 'Applebot-Extended',
    'DuckDuckBot',
)


def fail(msg):
    print(msg, file=sys.stderr)
    sys.exit(1)


def main():
    robots = open(os.path.join(SITE, 'robots.txt'), encoding='utf-8').read()
    if 'Sitemap: https://macaotube.org/sitemap.xml' not in robots:
        fail('robots.txt is missing the sitemap declaration')
    for bot in REQUIRED_BOTS:
        block = f'User-agent: {bot}\nAllow: /'
        if block not in robots:
            fail(f'robots.txt does not explicitly allow {bot}')

    llms_full = open(os.path.join(SITE, 'llms-full.txt'), encoding='utf-8').read()
    for needle in (
        'https://macaotube.org/start-here/',
        'https://macaotube.org/itineraries/',
        'https://macaotube.org/whats-on/',
        "Sean's Take",
        'https://www.meetmacao.com/',
        'https://macaotube.org/topics/food/',
    ):
        if needle not in llms_full:
            fail(f'llms-full.txt is missing {needle}')
    if '/partner/' in llms_full:
        fail('llms-full.txt should not list the partner/ads page')

    card_path = os.path.join(SITE, '.well-known', 'agent-card.json')
    card = json.load(open(card_path, encoding='utf-8'))
    for key in ('name', 'description', 'url', 'documentation', 'companion', 'endpoints'):
        if key not in card:
            fail(f'agent-card.json is missing {key}')
    if card['url'] != 'https://macaotube.org/':
        fail('agent-card.json url is not the canonical homepage')
    if card['companion'].get('url') != 'https://www.meetmacao.com/':
        fail('agent-card.json is missing the Meet Macao companion')
    docs = card['documentation']
    if docs.get('llmsTxt') != 'https://macaotube.org/llms.txt':
        fail('agent-card.json llmsTxt mismatch')
    if docs.get('llmsFullTxt') != 'https://macaotube.org/llms-full.txt':
        fail('agent-card.json llmsFullTxt mismatch')
    if docs.get('sitemap') != 'https://macaotube.org/sitemap.xml':
        fail('agent-card.json sitemap mismatch')

    key = open(os.path.join(HERE, 'indexnow_key.txt'), encoding='utf-8').read().strip()
    key_file = open(os.path.join(SITE, f'{key}.txt'), encoding='utf-8').read().strip()
    if key_file != key:
        fail('IndexNow key file does not match indexnow_key.txt')
    print('GEO files look good')


if __name__ == '__main__':
    main()
