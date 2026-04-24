async def discover_endpoints(session, url):
    print(f"\n[*] Discovering endpoints...")
    found = []
    
    with open("wordlists/endpoints.txt") as f:
        paths = f.read().splitlines()
    
    for path in paths:
        try:
            async with session.get(url + path) as response:
                if response.status not in [404, 400]:
                    print(f"[+] Found: {path} [{response.status}]")
                    found.append(path)
        except Exception as e:
            pass
    
    return found