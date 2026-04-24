async def test_auth(session, url, endpoints):
    print(f"\n[*] Testing Authentication...")
    vulnerable = []
    
    for endpoint in endpoints:
        try:
            async with session.get(url + endpoint) as response:
                if response.status == 200:
                    print(f"[!] CRITICAL - No auth: {endpoint}")
                    vulnerable.append(endpoint)
                elif response.status == 401:
                    print(f"[+] Protected: {endpoint}")
                elif response.status == 403:
                    print(f"[-] Forbidden: {endpoint}")
        except:
            pass
    
    return vulnerable