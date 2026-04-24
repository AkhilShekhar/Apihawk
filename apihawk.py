import asyncio
import aiohttp
import argparse
from modules.discovery import discover_endpoints
from modules.auth import test_auth

async def check_alive(session, url):
    try:
        async with session.get(url) as response:
            print(f"[+] Target is alive: {url} [{response.status}]")
            return True
    except Exception as e:
        print(f"[!] Target unreachable: {url}")
        return False
    
async def scan (url):
    async with aiohttp.ClientSession() as session:
        alive = await check_alive(session, url)
        if not alive:
            return
        
        endpoints = await discover_endpoints(session, url)
        print(f"\n[*] Found {len(endpoints)} endpoints")

        vulnerable = await test_auth(session, url, endpoints)
        print(f"[*] Vulnerable endpoints: {len(vulnerable)}")

def main():
    parser = argparse.ArgumentParser(description='APIHawk - API Security Scanner')
    parser.add_argument('--url', required=True, help='Target URL')
    args = parser.parse_args()
    asyncio.run(scan(args.url))

if __name__ == '__main__':
    main()

