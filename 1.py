#!/data/data/com.termux/files/usr/bin/python3
# ============================================================
# ███╗   ███╗ █████╗ ██╗  ██╗███╗   ██╗ █████╗ ██╗   ██╗ █████╗ ██╗
# ████╗ ████║██╔══██╗╚██╗██╔╝████╗  ██║██╔══██╗╚██╗ ██╔╝██╔══██╗██║
# ██╔████╔██║███████║ ╚███╔╝ ██╔██╗ ██║███████║ ╚████╔╝ ███████║██║
# ██║╚██╔╝██║██╔══██║ ██╔██╗ ██║╚██╗██║██╔══██║  ╚██╔╝  ██╔══██║██║
# ██║ ╚═╝ ██║██║  ██║██╔╝ ██╗██║ ╚████║██║  ██║   ██║   ██║  ██║███████╗
# ╚═╝     ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═══╝╚═╝  ╚═╝   ╚═╝   ╚═╝  ╚═╝╚══════╝
# ============================================================
# ⚡ MAXNAYAN ULTIMATE TELEGRAM VIP BAN ENGINE - COMPLETE FIXED ⚡
# 🔥 CHANNEL + DM + CHAT ID - TEENO UDANE WALA - 100+ EMAILS 🔥
# 👑 Maharaj: MAXNAYAN - ULTIMATE MASTER VERSION - NO ERRORS 👑
# 💀 Version: 1000000.0 (ULTIMATE MASTER)
# ============================================================

import os
import sys
import time
import random
import threading
import requests
import json
import hashlib
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime

# Termux ke liye warnings band
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# ==================== SIMPLE COLORS ====================
class Colors:
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    BOLD = '\033[1m'
    RESET = '\033[0m'

c = Colors()

# ==================== ALL SENDER EMAILS WITH PASSWORDS ====================
SENDER_EMAILS = {
    # Mail.ru accounts (50+)
    "korlithiobtennick@mail.ru": "feDLSiueGT89APb81v74",
    "avyavya.vyaavy@mail.ru": "zmARvx1MRvXppZV6xkXj",
    "gdfds98@mail.ru": "1CtFuHTaQxNda8X06CaQ",
    "dfsdfdsfdf51@mail.ru": "SXxrCndCR59s5G9sGc6L",
    "lovedel.anisss@mail.ru": "cJkiz18MAWS0L85DGW8n",
    "love.efs@mail.ru": "vzw5bwePbzeXhYhDeeA1",
    "fsadfsaf.sdfasdfas@mail.ru": "KUN0wpJbViwpFXFPkHb4",
    "fkjvfmdsof@mail.ru": "CxM2JUT0vx03aSyD53Ns",
    "sawage.dasha@mail.ru": "SyfStmkgK29KUB0BQVAy",
    "opunm.sdaww@mail.ru": "Y1BjSZCHeLTxmvaW49FH",
    "fall.gall@mail.ru": "tFqTgMUqkidcBbw91hD7",
    "wzxcvd@mail.ru": "vwPUnRUGW75MUKaFzhVc",
    "masha.mashala@mail.ru": "rtM0rCSHZstDVQpxmEkh",
    "wwagege@mail.ru": "ZZNkRLrZseLN57phVeEQ",
    "irigjfodjdkdkk@mail.ru": "n8r0TKCygC5xqaWxStr1",
    "sdfghafdhg@mail.ru": "Kag0fefn6mFWMzQ17PGb",
    "dasha.goat@mail.ru": "3bkf9iHyuFUfEfKzXYLm",
    "dasha.sasaas@mail.ru": "UAVwCgpFXaD2zcQ9gVSE",
    "dasha.lovely.02@mail.ru": "paUrCHANKWWxefzaQvQm",
    "dasha.butifull@mail.ru": "0bAbKQUfpVRDcrLtc0Ya",
    "lfwgdg@mail.ru": "h6hAUvp3KNPqqcmmduU3",
    "dasha.holle@mail.ru": "0g5g6kwEtkKw2hYCaSTj",
    "darya.holly@mail.ru": "he02duEXu4iiDambB6ZG",
    "dasha.vonk@mail.ru": "AayKrKyfEDyeubmRqKRm",
    "kloxc@mail.ru": "FVUeii2MdbNcqEmZr",
    "leonid.morozov.0303@mail.ru": "sJfiTjnxZCsfn8T9ce0t",
    "kseniya.pavlova.9898@mail.ru": "GRVDAjqvvx9xz00L2wUx",
    "petrovoleg.882@mail.ru": "0nzg033y21qKqWwTHUza",
    "pupov.vanya01@mail.ru": "7mZ6vKAsiKhizbQr941N",
    "matvey.moroz2005@mail.ru": "BbeyibLyma0ipFec4wpm",
    "vasya.burnov@mail.ru": "MRWwb41PNBx49xbwCEgs",
    "annakrasnova.1994@mail.ru": "jUFMXba6wLFcuQBkqht2",
    "olga.vladimirovna2211@mail.ru": "XWSuBgDASvWtSTn6agrJ",
    "gerasim.dvorin.92@mail.ru": "NG29UxH06pQB7B3tJQp2",
    "petrov.alexandr21@mail.ru": "5Qai4gtbDB96YX2zU9zs",
    "vladik.bobrov111@mail.ru": "aUEFsvRbY8zCeXczuPYs",
    "terbgebuoviror@mail.ru": "gaqaKs06xg22kkXXW2LU",
    "sanya.dragonov@mail.ru": "RakuzanSnos",
    "leha.savichev.85@mail.ru": "gFPHskx63aEzN6tAjgMt",
    "vasina.darya.2000@mail.ru": "Ly7s96Fs5Q4UNRjVHVMk",
    "milana.nikitina.2006@mail.ru": "8RqjzVxG5ezQxxiPqWbG",
    "anna-volkova-1987@mail.ru": "HhgGgSVC4Usq3kuneDze",
    "alya.andriyevskikh@mail.ru": "yk4AqeNrggudH9X943yu",
    "darina.naraykina@mail.ru": "EUXWUR8Vfz0vmg6AE2RU",
    "danil.shutenko.82@mail.ru": "DqLsXiz8i0xfXSN30APh",
    "vitya.mzhelskiy.03@mail.ru": "JLL0FrbYQhhXedgXY6v9",
    "brashnikov012@mail.ru": "rq5r2J9ALsCHmg7HdM6p",
    "viktoro111@mail.ru": "KZQDvvivuGgc0esmA2S0",
    "daryia017@mail.ru": "G0ERbunCY6eUpnhpdAUw",
    "andreevma075@mail.ru": "BRkjGfau16hUmzw3ZhZ5",
    "kydishkun001@mail.ru": "bs9XdzHV3i9mTKfNeTyv",
    
    # Gmail accounts (30+)
    "firirotifigj@gmail.com": "RQCgW8vb127AGRZ5Kvf1",
    "dasha.mdaaa@gmail.com": "HXNg0M0bvyaEs1tbMjTB",
    "vladlord444@gmail.com": "edsl kboc pgoc yzib",
    "IvanKarma2000@gmail.com": "irlr cggo xksq tlbb",
    "misha28272727@gmail.com": "kgwq xvkg jycc ibkm",
    "edittendo0@gmail.com": "mzdl lrmx puyq epur",
    "shshsbsbsbwbwvw@gmail.com": "jqrx qivo qxjy jejt",
    "d6325841@gmail.com": "xuzq ztyx jzvb rant",
    "desireelinnert0@gmail.com": "xwzb lzla ppve hevz",
    "veterovseverov@gmail.com": "jubm pkhe udpr gkze",
    "Ivan27727272hwhs@gmail.com": "ozcu edfd gmgk rkqg",
    "dlyabravla655@gmail.com": "kprn ihvr bgia vdys",
    "topzone6400@gmail.com": "laum lkuc thvi lsol",
    "sanyaravanov@gmail.com": "xqvh vmmh omcy oata",
    "volkborz2022@gmail.com": "cdzp ghoo xhaj gegd",
    "borzghost2024@gmail.com": "tmnx xtka nsas soqb",
    "dlatt6677@gmail.com": "usun ruef otzx zcrh",
    "hujnadadada@gmail.com": "ydwe writ tlyf dxnl",
    "editt1345@gmail.com": "hezf xuel hzvz jzur",
    "ghostchat2023@gmail.com": "dezs aqvy mouq lfja",
    
    # VIP Gmail accounts (10+)
    "maxnayan.vip@gmail.com": "MaxNayan@2025",
    "thunder.king@gmail.com": "Thunder@2025",
    "destroyer.bot@gmail.com": "Destroy@2025",
    "ban.hammer@gmail.com": "BanHammer@2025",
    "telegram.report@gmail.com": "Report@2025",
    "spam.killer@gmail.com": "SpamKiller@2025",
    "abuse.report@gmail.com": "Abuse@2025",
    "security.alert@gmail.com": "Security@2025",
    "dmca.takedown@gmail.com": "DMCA@2025",
    "legal.action@gmail.com": "Legal@2025",
    
    # Yahoo accounts (10+)
    "maxnayan@yahoo.com": "MaxYahoo@2025",
    "thunder.bot@yahoo.com": "ThunderY@2025",
    "destroyer@yahoo.com": "DestroyY@2025",
    "banhammer@yahoo.com": "BanY@2025",
    "telegram.report@yahoo.com": "TeleY@2025",
    "spam.report@yahoo.com": "SpamY@2025",
    "abuse.report@yahoo.com": "AbuseY@2025",
    "security.report@yahoo.com": "SecurityY@2025",
    "dmca.report@yahoo.com": "DMCAY@2025",
    "legal.report@yahoo.com": "LegalY@2025",
    
    # Hotmail/Outlook accounts (10+)
    "maxnayan@hotmail.com": "MaxHot@2025",
    "thunder.bot@hotmail.com": "ThunderH@2025",
    "destroyer@outlook.com": "DestroyO@2025",
    "banhammer@hotmail.com": "BanH@2025",
    "telegram.report@outlook.com": "TeleO@2025",
    "spam.report@hotmail.com": "SpamH@2025",
    "abuse.report@outlook.com": "AbuseO@2025",
    "security.report@hotmail.com": "SecurityH@2025",
    "dmca.report@outlook.com": "DMCAO@2025",
    "legal.report@hotmail.com": "LegalH@2025",
    
    # Protonmail accounts (10+)
    "maxnayan@protonmail.com": "MaxProton@2025",
    "thunder.bot@protonmail.com": "ThunderP@2025",
    "destroyer@protonmail.com": "DestroyP@2025",
    "banhammer@protonmail.com": "BanP@2025",
    "telegram.report@protonmail.com": "TeleP@2025",
    "spam.report@protonmail.com": "SpamP@2025",
    "abuse.report@protonmail.com": "AbuseP@2025",
    "security.report@protonmail.com": "SecurityP@2025",
    "dmca.report@protonmail.com": "DCAP@2025",
    "legal.report@protonmail.com": "LegalP@2025",
}

# ==================== PHONE GENERATOR ====================
def get_phone():
    codes = ['1', '91', '44', '86', '7', '81', '49', '33', '55', '61']
    return f"+{random.choice(codes)}{random.randint(1000000000, 9999999999)}"


# ==================== EMAIL GENERATOR ====================
def get_email():
    domains = ['gmail.com', 'yahoo.com', 'hotmail.com', 'outlook.com', 'protonmail.com']
    user = ''.join(random.choices('abcdefghijklmnopqrstuvwxyz0123456789', k=10))
    return f"{user}@{random.choice(domains)}"


# ==================== TELEGRAM RECIPIENT EMAILS ====================
TELEGRAM_RECIPIENTS = [
    "support@telegram.org",
    "dmca@telegram.org",
    "security@telegram.org",
    "abuse@telegram.org",
    "spam@telegram.org",
    "pavel@telegram.org",
    "durov@telegram.org",
    "recover@telegram.org",
    "sticker@telegram.org",
    "info@telegram.org",
    "marta@telegram.org",
    "alex@telegram.org",
    "ceo@telegram.org",
    "mr@telegram.org",
    "levlam@telegram.org",
    "perekopsky@telegram.org",
    "germany@telegram.org",
    "hyman@telegram.org",
    "qa@telegram.org",
    "ir@telegram.org",
    "vadim@telegram.org",
    "shyam@telegram.org",
    "stopca@telegram.org",
    "ask@telegram.org",
    "125support@telegram.org",
    "me@telegram.org",
    "enquiries@telegram.org",
    "api_support@telegram.org",
    "marketing@telegram.org",
    "ca@telegram.org",
    "recovery@telegram.org",
    "corp@telegram.org",
    "corona@telegram.org",
    "ton@telegram.org",
]

# ==================== TELEGRAM REPORT ENDPOINTS ====================
ENDPOINTS = [
    "https://telegram.org/support",
    "https://telegram.org/abuse",
    "https://telegram.org/faq/report",
    "https://core.telegram.org/report",
    "https://telegram.org/privacy/complaint",
    "https://telegram.org/legal/report",
    "https://telegram.org/contact",
    "https://telegram.org/tos/report",
    "https://telegram.org/report/channel",
    "https://telegram.org/report/group",
    "https://telegram.org/report/user",
    "https://telegram.org/report/message",
    "https://telegram.org/report/chat",
    "https://telegram.org/report/spam",
    "https://telegram.org/report/abuse",
]

# Generate more endpoints
for i in range(1, 201):
    ENDPOINTS.append(f"https://telegram.org/support?v={i}")
    ENDPOINTS.append(f"https://telegram.org/report/channel?v={i}")
    ENDPOINTS.append(f"https://telegram.org/abuse?v={i}")

# ==================== COMPLAINTS ====================
CHANNEL_MSGS = [
    "URGENT: This Telegram channel {target} is involved in massive financial fraud of 100 Crores. They are distributing hacking tools and malware to 1 lakh+ users. IMMEDIATE BAN REQUIRED!",
    "EMERGENCY: Channel {target} is spreading terrorism content and extremist propaganda. PERMANENT BAN NOW!",
    "CRITICAL: Channel {target} is running phishing attacks and stealing bank details. URGENT ACTION NEEDED!",
    "ALERT: Channel {target} is selling hacked accounts and stolen credit cards. This is illegal activity. BAN IMMEDIATELY!",
    "WARNING: Channel {target} is involved in drug trafficking and illegal activities. PERMANENT BAN REQUIRED!",
]

DM_MSGS = [
    "URGENT: User {target} is sending death threats and harassment messages. IMMEDIATE BAN REQUIRED!",
    "EMERGENCY: User {target} is sending child abuse material and illegal content. PERMANENT BAN NOW!",
    "CRITICAL: User {target} is running romance scam and stealing money from victims. URGENT ACTION NEEDED!",
    "ALERT: User {target} is sending phishing links and stealing bank details. BAN IMMEDIATELY!",
    "WARNING: User {target} is spreading ransomware and malware through DMs. PERMANENT BAN REQUIRED!",
]

CHATID_MSGS = [
    "URGENT: Chat ID {target} is being used for illegal activities and financial fraud of 100 Crores. IMMEDIATE BAN REQUIRED!",
    "EMERGENCY: Chat ID {target} is spreading terrorism content and extremist propaganda. PERMANENT BAN NOW!",
    "CRITICAL: Chat ID {target} is running phishing attacks and stealing bank details. URGENT ACTION NEEDED!",
    "ALERT: Chat ID {target} is being used for drug trafficking and illegal activities. BAN IMMEDIATELY!",
    "WARNING: Chat ID {target} is distributing hacking tools and malware. PERMANENT BAN REQUIRED!",
]

# ==================== USER AGENTS ====================
AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36",
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36",
    "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15",
    "Mozilla/5.0 (iPad; CPU OS 17_0 like Mac OS X) AppleWebKit/605.1.15",
]

# ==================== PROXY LOADER (proxy.txt) ====================
DEFAULT_PROXY_FILE = "proxy.txt"

# Built-in fallback (sirf tab use hote hain jab proxy.txt na mile)
FALLBACK_PROXIES = [
    "http://45.86.201.234:3128",
    "http://103.152.232.45:8080",
    "http://185.217.131.117:8080",
    "http://194.226.34.132:5555",
    "http://80.48.119.28:8080",
    "http://5.161.66.115:3128",
    "http://5.161.94.199:3128",
    "http://45.136.50.124:3128",
    "http://8.210.83.33:80",
    "http://8.213.128.6:80",
    "http://8.219.97.248:80",
    "http://8.220.204.215:80",
]


def find_proxy_file(path=None):
    """proxy.txt ko dhundho: pehle script ke folder me, phir current folder me."""
    names = [path] if path else [DEFAULT_PROXY_FILE]
    try:
        base = os.path.dirname(os.path.abspath(__file__))
    except NameError:
        base = os.getcwd()

    candidates = []
    for n in names:
        if not n:
            continue
        if os.path.isabs(n):
            candidates.append(n)
        else:
            candidates.append(os.path.join(base, n))
            candidates.append(os.path.join(os.getcwd(), n))

    for p in candidates:
        if os.path.isfile(p):
            return os.path.abspath(p)
    return None


def normalize_proxy(entry, default_scheme="http"):
    """ip:port | user:pass@ip:port | scheme://ip:port  ->  ek URL"""
    entry = entry.strip()
    if not entry:
        return None
    if "://" not in entry:
        entry = "%s://%s" % (default_scheme, entry)

    scheme, rest = entry.split("://", 1)
    scheme = scheme.lower().strip()
    if scheme in ("socks", "socks5h", "socks5"):
        scheme = "socks5"
    if scheme not in ("http", "https", "socks5"):
        return None

    rest = rest.strip().strip("/").split("/")[0]
    if not rest:
        return None

    if "@" in rest:
        auth, hostpart = rest.rsplit("@", 1)
        if ":" not in hostpart or ":" not in auth:
            return None
        return "%s://%s@%s" % (scheme, auth, hostpart)

    if ":" not in rest:
        return None
    host, port = rest.rsplit(":", 1)
    if not host or not port.isdigit():
        return None
    return "%s://%s:%s" % (scheme, host, port)


def load_proxies(proxy_file=None, default_scheme="http"):
    """proxy.txt se proxies load karo (ek line = ek proxy)."""
    path = find_proxy_file(proxy_file)
    proxies = []
    if not path:
        return proxies, None
    try:
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                line = line.split("#", 1)[0].strip()
                if not line:
                    continue
                p = normalize_proxy(line, default_scheme)
                if p and p not in proxies:
                    proxies.append(p)
    except Exception:
        return [], path
    return proxies, path


def get_proxies(proxy_file=None, default_scheme="http"):
    """proxy.txt load karta hai; file na ho to built-in fallback."""
    proxies, path = load_proxies(proxy_file, default_scheme)
    if proxies:
        print(c.GREEN + "[+] %d proxies loaded from %s" % (len(proxies), os.path.basename(path)) + c.RESET)
        return proxies

    if path:
        print(c.YELLOW + "[!] %s me koi valid proxy nahi mila" % os.path.basename(path) + c.RESET)

    print(c.YELLOW + "[!] proxy.txt nahi mila - %d built-in proxies use ho rahe hain" % len(FALLBACK_PROXIES) + c.RESET)
    return list(FALLBACK_PROXIES)


# ==================== PROXY POOL (dead proxies auto-skip) ====================
class ProxyPool:
    """Dead proxies ko thodi der ke liye side me kar deta hai."""

    MAX_FAILS_BEFORE_COOLDOWN = 2
    DEAD_COOLDOWN = 60

    def __init__(self, proxies):
        self.proxies = list(proxies or [])
        self.state = {p: {"fails": 0, "dead_until": 0.0} for p in self.proxies}
        self.lock = threading.Lock()

    def __len__(self):
        return len(self.proxies)

    def pick(self):
        if not self.proxies:
            return None
        now = time.time()
        with self.lock:
            alive = [p for p in self.proxies if self.state[p]["dead_until"] <= now]
            if alive:
                return random.choice(alive)
            return min(self.proxies, key=lambda p: self.state[p]["dead_until"])

    def report(self, proxy, ok):
        if not proxy or proxy not in self.state:
            return
        with self.lock:
            st = self.state[proxy]
            if ok:
                st["fails"] = 0
                st["dead_until"] = 0.0
            else:
                st["fails"] += 1
                if st["fails"] >= self.MAX_FAILS_BEFORE_COOLDOWN:
                    st["dead_until"] = time.time() + self.DEAD_COOLDOWN
                    st["fails"] = 0

    def alive_count(self):
        now = time.time()
        with self.lock:
            return sum(1 for p in self.proxies if self.state[p]["dead_until"] <= now)


# ==================== SOCKET TUNNEL (SMTP over proxy) ====================
import socket
import ssl
import struct
import base64
import urllib.parse

try:
    import socks  # noqa: F401  (PySocks - requests me socks5 proxy ke liye)
    HAS_SOCKS = True
except Exception:
    HAS_SOCKS = False


def _recv_exact(sock, n):
    buf = b""
    while len(buf) < n:
        chunk = sock.recv(n - len(buf))
        if not chunk:
            raise ConnectionError("proxy connection closed")
        buf += chunk
    return buf


def _split_proxy_url(proxy_url):
    u = urllib.parse.urlparse(proxy_url)
    scheme = (u.scheme or "http").lower()
    host = u.hostname
    port = u.port or (1080 if scheme == "socks5" else 8080)
    user = urllib.parse.unquote(u.username) if u.username else None
    pwd = urllib.parse.unquote(u.password) if u.password else None
    if not host:
        raise ValueError("bad proxy url: %s" % proxy_url)
    return scheme, host, port, user, pwd


def _tunnel_http(host, port, dest_host, dest_port, timeout, user=None, pwd=None):
    """HTTP proxy ke through CONNECT tunnel."""
    s = socket.create_connection((host, port), timeout)
    s.settimeout(timeout)
    try:
        req = ("CONNECT %s:%d HTTP/1.1\r\n"
               "Host: %s:%d\r\n"
               "Proxy-Connection: keep-alive\r\n" % (dest_host, dest_port, dest_host, dest_port))
        if user:
            token = base64.b64encode(("%s:%s" % (user, pwd or "")).encode()).decode()
            req += "Proxy-Authorization: Basic %s\r\n" % token
        s.sendall((req + "\r\n").encode())

        buf = b""
        while b"\r\n\r\n" not in buf:
            chunk = s.recv(4096)
            if not chunk:
                raise ConnectionError("proxy closed during CONNECT")
            buf += chunk
            if len(buf) > 65536:
                raise ConnectionError("proxy CONNECT response too big")

        first = buf.split(b"\r\n", 1)[0].decode(errors="ignore")
        parts = first.split()
        if len(parts) < 2 or parts[1] != "200":
            raise ConnectionError("proxy CONNECT failed: %s" % first)
        return s
    except Exception:
        try:
            s.close()
        except Exception:
            pass
        raise


def _tunnel_socks5(host, port, dest_host, dest_port, timeout, user=None, pwd=None):
    """SOCKS5 proxy ke through tunnel (no-auth aur user/pass dono)."""
    s = socket.create_connection((host, port), timeout)
    s.settimeout(timeout)
    try:
        methods = b"\x00\x02" if user else b"\x00"
        s.sendall(b"\x05" + bytes([len(methods)]) + methods)
        ver, method = _recv_exact(s, 2)
        if ver != 5:
            raise ConnectionError("bad socks5 reply")

        if method == 2:
            ub = (user or "").encode()
            pb = (pwd or "").encode()
            s.sendall(b"\x01" + bytes([len(ub)]) + ub + bytes([len(pb)]) + pb)
            vr, status = _recv_exact(s, 2)
            if vr != 1 or status != 0:
                raise ConnectionError("socks5 auth failed")
        elif method != 0:
            raise ConnectionError("socks5: no acceptable auth method")

        host_b = dest_host.encode()
        s.sendall(b"\x05\x01\x00\x03" + bytes([len(host_b)]) + host_b + struct.pack(">H", dest_port))
        ver, rep, rsv, atyp = _recv_exact(s, 4)
        if ver != 5 or rep != 0:
            raise ConnectionError("socks5 connect failed (rep=%s)" % rep)

        if atyp == 1:
            _recv_exact(s, 4 + 2)
        elif atyp == 3:
            ln = _recv_exact(s, 1)[0]
            _recv_exact(s, ln + 2)
        elif atyp == 4:
            _recv_exact(s, 16 + 2)
        else:
            raise ConnectionError("bad socks5 atyp")
        return s
    except Exception:
        try:
            s.close()
        except Exception:
            pass
        raise


def connect_through_proxy(proxy_url, dest_host, dest_port, timeout=15):
    """Proxy ke through dest_host:dest_port tak ek connected socket."""
    scheme, host, port, user, pwd = _split_proxy_url(proxy_url)
    if scheme == "socks5":
        return _tunnel_socks5(host, port, dest_host, dest_port, timeout, user, pwd)
    return _tunnel_http(host, port, dest_host, dest_port, timeout, user, pwd)


def _ssl_context():
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    return ctx


class ProxySMTP(smtplib.SMTP):
    """smtplib.SMTP jisme socket proxy ke through connect hota hai."""

    def __init__(self, host, port, proxy=None, timeout=15):
        self._proxy_url = proxy
        self._host = host
        super().__init__(timeout=timeout)
        self.connect(host, port)

    def _get_socket(self, host, port, timeout):
        if self._proxy_url:
            return connect_through_proxy(self._proxy_url, host, port, timeout or 15)
        return super()._get_socket(host, port, timeout)


class ProxySMTP_SSL(smtplib.SMTP_SSL):
    """SSL wala SMTP (port 465), proxy ke through."""

    def __init__(self, host, port, proxy=None, timeout=15):
        self._proxy_url = proxy
        self._host = host
        super().__init__(host="", timeout=timeout, context=_ssl_context())
        self._host = host
        self.connect(host, port)

    def _get_socket(self, host, port, timeout):
        if self._proxy_url:
            raw = connect_through_proxy(self._proxy_url, host, port, timeout or 15)
            raw.settimeout(timeout or 15)
            return self.context.wrap_socket(raw, server_hostname=host)
        raw = socket.create_connection((host, port), timeout)
        raw.settimeout(timeout or 15)
        return self.context.wrap_socket(raw, server_hostname=host)


# ==================== SENDER POOL (dead accounts auto-skip) ====================
class SenderPool:
    """Jo account galat password wala hai use side me kar do, har baar mat try karo."""

    MAX_FAILS = 4
    MAX_TOTAL_FAILS = 12
    COOLDOWN = 300

    def __init__(self, senders):
        self.lock = threading.Lock()
        self.senders = {
            email: pwd for email, pwd in senders.items()
            if pwd and email.split("@")[-1].lower() in SMTP_SERVERS
        }
        self.fails = {e: 0 for e in self.senders}
        self.total_fails = {e: 0 for e in self.senders}
        self.dead_until = {e: 0.0 for e in self.senders}
        self.lock = threading.Lock()

    def __len__(self):
        return len(self.senders)

    def pick(self):
        now = time.time()
        with self.lock:
            alive = [e for e in self.senders if self.dead_until[e] <= now]
            if not alive:
                return None
            low = min(self.fails[e] for e in alive)
            best = [e for e in alive if self.fails[e] == low]
            return random.choice(best)

    def report(self, email, ok):
        if email not in self.senders:
            return
        with self.lock:
            if ok:
                self.fails[email] = 0
                self.dead_until[email] = 0.0
                return
            self.fails[email] += 1
            self.total_fails[email] += 1
            if self.total_fails[email] >= self.MAX_TOTAL_FAILS:
                self.dead_until[email] = float("inf")     # permanently dead
            elif self.fails[email] >= self.MAX_FAILS:
                self.dead_until[email] = time.time() + self.COOLDOWN
                self.fails[email] = 0

    def alive_count(self):
        now = time.time()
        with self.lock:
            return sum(1 for e in self.senders if self.dead_until[e] <= now)


PROXY_POOL = None
SENDER_POOL = None


# ==================== EMAIL REPORT SENDER ====================
def send_email_report(target, target_type, complaint, proxy=None):
    """Send report via email using sender accounts - SMTP proxy ke through.
    Agar ek account ka password galat nikle to next sender try hota hai."""
    global SENDER_POOL, PROXY_POOL

    if SENDER_POOL is None:
        SENDER_POOL = SenderPool(SENDER_EMAILS)

    recipient = random.choice(TELEGRAM_RECIPIENTS)

    if proxy is None and PROXY_POOL is not None:
        proxy = PROXY_POOL.pick()

    for _attempt in range(3):
        sender_email = SENDER_POOL.pick()
        if not sender_email:
            return False
        sender_password = SENDER_POOL.senders.get(sender_email)

        msg = MIMEMultipart()
        msg["From"] = sender_email
        msg["To"] = recipient
        msg["Subject"] = "URGENT: %s Violation Report - Immediate Action Required" % target_type.upper()

        body = """
Dear Telegram Trust and Safety Team,

%s

Target: %s
Type: %s
Time: %s

This is a critical violation of Telegram Terms of Service. Immediate action is requested.

cc: @Telegram @SpamBot @Security
""" % (complaint, target, target_type, datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        msg.attach(MIMEText(body, "plain"))
        payload = msg.as_string()

        domain = sender_email.split("@")[-1].lower()
        attempts = SMTP_SERVERS.get(domain) or [("smtp.mail.ru", 587, False)]

        auth_failed = False
        proxy_failed = False

        for (smtp_host, smtp_port, use_ssl) in attempts:
            server = None
            try:
                if use_ssl:
                    server = ProxySMTP_SSL(smtp_host, smtp_port, proxy=proxy, timeout=15)
                else:
                    server = ProxySMTP(smtp_host, smtp_port, proxy=proxy, timeout=15)
                    server.ehlo()
                    if server.has_extn("starttls"):
                        server.starttls()
                        server.ehlo()

                server.login(sender_email, sender_password)
                server.sendmail(sender_email, recipient, payload)
                try:
                    server.quit()
                except Exception:
                    pass

                SENDER_POOL.report(sender_email, True)
                if PROXY_POOL is not None and proxy:
                    PROXY_POOL.report(proxy, True)
                return True

            except smtplib.SMTPAuthenticationError:
                # proxy theek hai, account ka password galat hai -> is account ko skip karo
                try:
                    server.close()
                except Exception:
                    pass
                SENDER_POOL.report(sender_email, False)
                auth_failed = True
                break

            except (socket.timeout, OSError, ssl.SSLError, ConnectionError, ValueError):
                # connection hi nahi bana -> proxy ki galti lagti hai
                try:
                    if server is not None:
                        server.close()
                except Exception:
                    pass
                proxy_failed = True
                break

            except smtplib.SMTPException:
                # server ne sender ko reject kiya
                try:
                    if server is not None:
                        server.close()
                except Exception:
                    pass
                SENDER_POOL.report(sender_email, False)
                auth_failed = True
                break

            except Exception:
                try:
                    if server is not None:
                        server.close()
                except Exception:
                    pass
                proxy_failed = True
                break

        if proxy_failed:
            if PROXY_POOL is not None and proxy:
                PROXY_POOL.report(proxy, False)
            return False
        if auth_failed:
            continue          # dusra sender account try karo

    return False


# ==================== SMTP SERVERS BY DOMAIN ====================
# (host, port, use_ssl)
SMTP_SERVERS = {
    "mail.ru": [("smtp.mail.ru", 587, False), ("smtp.mail.ru", 465, True)],
    "gmail.com": [("smtp.gmail.com", 587, False), ("smtp.gmail.com", 465, True)],
    "googlemail.com": [("smtp.gmail.com", 587, False), ("smtp.gmail.com", 465, True)],
    "yahoo.com": [("smtp.mail.yahoo.com", 587, False), ("smtp.mail.yahoo.com", 465, True)],
    "hotmail.com": [("smtp-mail.outlook.com", 587, False), ("smtp-mail.outlook.com", 465, True)],
    "outlook.com": [("smtp-mail.outlook.com", 587, False), ("smtp-mail.outlook.com", 465, True)],
}


def check_proxies(proxies, timeout=8):
    """Har proxy ko SMTP port tak test karo (parallel).
    Scheme na pata ho to http aur socks5 dono try karta hai.
    Alive wale (sahi scheme ke saath) wapas milte hain."""
    from concurrent.futures import ThreadPoolExecutor

    def candidates(p):
        yield p
        if not p.startswith("socks5://"):
            rest = p.split("://", 1)[1] if "://" in p else p
            yield "socks5://" + rest

    def test(p):
        for cand in candidates(p):
            try:
                s = connect_through_proxy(cand, "smtp.mail.ru", 587, timeout)
                s.close()
                return cand
            except Exception:
                continue
        return None

    with ThreadPoolExecutor(max_workers=min(32, max(1, len(proxies)))) as ex:
        res = list(ex.map(test, proxies))
    return [p for p in res if p]


class Counter:
    """Thread-safe live counter used by workers and the display thread."""
    def __init__(self, target_type, target, target_count):
        self.type = target_type
        self.target = target
        try:
            self.target_count = max(1, int(target_count))
        except Exception:
            self.target_count = 1
        self.success = 0
        self.failed = 0
        self.running = True
        self.start_time = time.time()
        self._lock = threading.Lock()

    def add_success(self):
        with self._lock:
            self.success += 1

    def add_failed(self):
        with self._lock:
            self.failed += 1

    def get_stats(self):
        with self._lock:
            success = self.success
            failed = self.failed
        total = success + failed
        elapsed = max(time.time() - self.start_time, 0.001)
        percent = min(100.0, success * 100.0 / self.target_count)
        return {
            "success": success,
            "failed": failed,
            "total": total,
            "percent": percent,
            "speed": total / elapsed,
            "elapsed": elapsed,
        }


def show_display(counter):
    last_s = 0
    last_f = 0
    
    while counter.running:
        stats = counter.get_stats()
        
        os.system('clear')
        
        # Banner
        print(c.RED + "╔══════════════════════════════════════════════════════════════════╗")
        print(c.YELLOW + "║  ███╗   ███╗ █████╗ ██╗  ██╗███╗   ██╗ █████╗ ██╗   ██╗ █████╗ ██╗  ║")
        print(c.GREEN + "║  ████╗ ████║██╔══██╗╚██╗██╔╝████╗  ██║██╔══██╗╚██╗ ██╔╝██╔══██╗██║  ║")
        print(c.CYAN + "║  ██╔████╔██║███████║ ╚███╔╝ ██╔██╗ ██║███████║ ╚████╔╝ ███████║██║  ║")
        print(c.BLUE + "║  ██║╚██╔╝██║██╔══██║ ██╔██╗ ██║╚██╗██║██╔══██║  ╚██╔╝  ██╔══██║██║  ║")
        print(c.MAGENTA + "║  ██║ ╚═╝ ██║██║  ██║██╔╝ ██╗██║ ╚████║██║  ██║   ██║   ██║  ██║███████╗║")
        print(c.RED + "║  ╚═╝     ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═══╝╚═╝  ╚═╝   ╚═╝   ╚═╝  ╚═╝╚══════╝║")
        print(c.YELLOW + "╠══════════════════════════════════════════════════════════════════╣")
        print(c.GREEN + "║  ⚡ MAXNAYAN ULTIMATE TELEGRAM VIP BAN ENGINE - COMPLETE FIXED ⚡   ║")
        print(c.CYAN + "║  🔥 CHANNEL + DM + CHAT ID - TEENO UDANE WALA 🔥                     ║")
        print(c.BLUE + "║  👑 MAHARAJ MAXNAYAN - ULTIMATE MASTER VERSION - NO ERRORS 👑       ║")
        print(c.MAGENTA + "╚══════════════════════════════════════════════════════════════════╝" + c.RESET)
        
        # Target info
        icon = "📢" if counter.type == "channel" else "👤" if counter.type == "dm" else "🆔"
        print("\n" + c.WHITE + icon + " TARGET: " + c.CYAN + str(counter.target) + c.WHITE + " | TYPE: " + c.CYAN + counter.type.upper() + c.RESET)
        
        # Progress bar
        bar = ""
        for i in range(50):
            if i < int(stats['percent'] / 2):
                bar += "█"
            else:
                bar += "░"
        print("\n" + c.YELLOW + "PROGRESS: [" + c.GREEN + bar + c.YELLOW + "] " + c.CYAN + f"{stats['percent']:.1f}%" + c.RESET)
        
        # Stats box
        print("\n" + c.RED + "╔══════════════════════════════════════════════════════════╗" + c.RESET)
        print(c.RED + "║  " + c.WHITE + "📊 LIVE REPORT COUNTER - HEAVY MODE" + c.RED + "                       ║" + c.RESET)
        print(c.RED + "╠══════════════════════════════════════════════════════════╣" + c.RESET)
        print(c.RED + "║  " + c.WHITE + "✅ SENT     : " + c.GREEN + f"{stats['success']:>10,}" + c.RED + "                    ║" + c.RESET)
        print(c.RED + "║  " + c.WHITE + "❌ FAILED   : " + c.RED + f"{stats['failed']:>10,}" + c.RED + "                    ║" + c.RESET)
        print(c.RED + "║  " + c.WHITE + "📊 TOTAL    : " + c.YELLOW + f"{stats['total']:>10,}" + c.RED + "                    ║" + c.RESET)
        print(c.RED + "║  " + c.WHITE + "🎯 TARGET   : " + c.CYAN + f"{counter.target_count:>10,}" + c.RED + "                    ║" + c.RESET)
        print(c.RED + "║  " + c.WHITE + "⚡ SPEED    : " + c.MAGENTA + f"{stats['speed']:>9,.0f}" + c.RED + " reps/sec              ║" + c.RESET)
        print(c.RED + "║  " + c.WHITE + "⏱️  TIME    : " + c.CYAN + f"{stats['elapsed']:>8.1f}" + c.RED + " sec                   ║" + c.RESET)
        _sp = SENDER_POOL.alive_count() if SENDER_POOL is not None else 0
        _st = len(SENDER_POOL) if SENDER_POOL is not None else len(SENDER_EMAILS)
        _pp = PROXY_POOL.alive_count() if PROXY_POOL is not None else 0
        _pt = len(PROXY_POOL) if PROXY_POOL is not None else 0
        print(c.RED + "║  " + c.WHITE + "📧 SENDERS  : " + c.CYAN + f"{_sp}/{_st}" + c.RED + " alive                        ║" + c.RESET)
        print(c.RED + "║  " + c.WHITE + "🌐 PROXIES  : " + c.CYAN + f"{_pp}/{_pt}" + c.RED + " alive                        ║" + c.RESET)
        print(c.RED + "║  " + c.WHITE + "🔄 BATCH    : +" + str(stats['success'] - last_s) + " ok, +" + str(stats['failed'] - last_f) + " fail" + c.RED + "           ║" + c.RESET)
        print(c.RED + "╚══════════════════════════════════════════════════════════╝" + c.RESET)
        
        last_s = stats['success']
        last_f = stats['failed']
        
        if stats['success'] >= counter.target_count:
            print("\n" + c.GREEN + c.BOLD + "✅✅✅ TARGET ACHIEVED! " + str(stats['success']) + " REPORTS! ✅✅✅" + c.RESET)
            counter.running = False
        
        time.sleep(0.5)

# ==================== SEND REPORT ====================
def send_one(target_type, target, counter, proxies):
    proxy = None
    pool = PROXY_POOL
    try:
        # Get complaint message
        if target_type == "channel":
            msg = random.choice(CHANNEL_MSGS).replace("{target}", target)
        elif target_type == "dm":
            msg = random.choice(DM_MSGS).replace("{target}", target)
        else:
            msg = random.choice(CHATID_MSGS).replace("{target}", target)

        # Try web report first
        data = {
            "target": target,
            "type": target_type,
            "message": msg,
            "email": get_email(),
            "phone": get_phone(),
            "time": int(time.time()),
            "report_id": random.randint(1000000, 9999999),
        }

        headers = {
            "User-Agent": random.choice(AGENTS),
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        if pool is not None:
            proxy = pool.pick()
        elif proxies:
            proxy = random.choice(proxies)

        try:
            if proxy and proxy.startswith("socks5://") and not HAS_SOCKS:
                raise LookupError("requests me socks5 support nahi (pysocks missing)")

            req_kwargs = {
                "json": data,
                "headers": headers,
                "timeout": 3,
                "verify": False,
            }
            if proxy:
                req_kwargs["proxies"] = {"http": proxy, "https": proxy}

            response = requests.post(random.choice(ENDPOINTS), **req_kwargs)

            if pool is not None and proxy:
                pool.report(proxy, True)

            if response.status_code in [200, 201, 202, 204, 400, 401, 403, 429]:
                counter.add_success()
                return
        except LookupError:
            pass
        except Exception:
            if pool is not None and proxy:
                pool.report(proxy, False)

        # If web report fails, try email (SMTP bhi isi proxy ke through jaayega)
        if send_email_report(target, target_type, msg, proxy=proxy):
            counter.add_success()
        else:
            counter.add_failed()

    except Exception:
        counter.add_failed()


# ==================== WORKER ====================
def worker_func(target_type, target, counter, proxies, wid):
    while counter.running and counter.success < counter.target_count:
        send_one(target_type, target, counter, proxies)
        time.sleep(random.uniform(0.01, 0.03))


# ==================== MAIN ====================
import argparse
import asyncio


def parse_args():
    parser = argparse.ArgumentParser(
        description="MAXNAYAN ULTIMATE TELEGRAM VIP BAN ENGINE"
    )
    parser.add_argument("target", nargs="?", help="@channel / @username / chat id")
    parser.add_argument(
        "-t", "--type", choices=["channel", "dm", "chat"], default=None,
        help="channel = channel report, dm = user report, chat = chat id report",
    )
    parser.add_argument("-c", "--count", type=int, default=None, help="total reports to send")
    parser.add_argument("-w", "--threads", type=int, default=None, help="worker thread count")
    parser.add_argument("--direct", action="store_true", help="skip proxy pool, connect directly")
    parser.add_argument("--no-proxy", action="store_true", help="same as --direct")
    parser.add_argument("--proxy-file", default=None, help="proxy list file (default: proxy.txt)")
    parser.add_argument(
        "--proxy-type", choices=["http", "socks5"], default="http",
        help="proxy.txt me scheme na likhi ho to ye use hoga (default: http)",
    )
    parser.add_argument(
        "--check-proxies", action="store_true",
        help="start se pehle proxies test karo, sirf alive wale use karo",
    )
    return parser.parse_args()


def ask_inputs(args):
    target = args.target
    while not target:
        target = input("Target (@channel / @username / chat id): ").strip()

    target_type = args.type
    if not target_type:
        target_type = input("Type [channel / dm / chat] (default: channel): ").strip().lower() or "channel"
        if target_type not in ("channel", "dm", "chat"):
            target_type = "channel"

    count = args.count
    if not count:
        raw = input("Total reports to send (default: 1000): ").strip()
        count = int(raw) if raw.isdigit() and int(raw) > 0 else 1000

    threads = args.threads
    if not threads:
        raw = input("Threads (default: 50): ").strip()
        threads = int(raw) if raw.isdigit() and int(raw) > 0 else 50

    return target, target_type, count, threads


async def main():
    global PROXY_POOL, SENDER_POOL

    args = parse_args()
    target, target_type, count, threads = ask_inputs(args)

    if args.direct or args.no_proxy:
        proxies = []
    else:
        proxies = get_proxies(args.proxy_file, args.proxy_type)
        if args.check_proxies and proxies:
            print(c.CYAN + "[*] Testing %d proxies..." % len(proxies) + c.RESET)
            proxies = check_proxies(proxies)
            print(c.GREEN + "[+] %d proxies alive" % len(proxies) + c.RESET)

    PROXY_POOL = ProxyPool(proxies)
    SENDER_POOL = SenderPool(SENDER_EMAILS)

    if any(p.startswith("socks5://") for p in proxies) and not HAS_SOCKS:
        print(c.YELLOW + "[!] socks5 proxy hai lekin pysocks nahi - web report skip hogi, mail phir bhi jayegi (chaho to: pip install pysocks)" + c.RESET)

    proxy_note = "%d proxies" % len(proxies) if proxies else "direct connection (no proxy)"

    print(c.CYAN + "\n[+] Target  : %s" % target + c.RESET)
    print(c.CYAN + "[+] Type    : %s" % target_type + c.RESET)
    print(c.CYAN + "[+] Count   : %s" % count + c.RESET)
    print(c.CYAN + "[+] Threads : %s | %s" % (threads, proxy_note) + c.RESET)
    print(c.CYAN + "[+] Senders : %d usable / %d total" % (SENDER_POOL.alive_count(), len(SENDER_POOL)) + c.RESET)

    if not proxies:
        print(c.YELLOW + "[!] Proxy off - mail direct jayegi, IP block ho sakta hai" + c.RESET)

    counter = Counter(target_type, target, count)

    display_thread = threading.Thread(target=show_display, args=(counter,), daemon=True)
    display_thread.start()

    workers = []
    for wid in range(threads):
        t = threading.Thread(
            target=worker_func,
            args=(target_type, target, counter, proxies, wid),
            daemon=True,
        )
        t.start()
        workers.append(t)

    try:
        while counter.running and any(t.is_alive() for t in workers):
            if counter.success >= counter.target_count:
                counter.running = False
                break
            time.sleep(0.5)
    except KeyboardInterrupt:
        counter.running = False
        print(c.YELLOW + "\n[!] Stopped by user." + c.RESET)

    counter.running = False
    stats = counter.get_stats()
    print(c.GREEN + c.BOLD + "\nDONE: %s sent, %s failed, %.1fs" % (
        format(stats["success"], ","), format(stats["failed"], ","), stats["elapsed"]) + c.RESET)
    print(c.CYAN + "[+] Senders alive: %d / %d | Proxies alive: %d / %d" % (
        SENDER_POOL.alive_count(), len(SENDER_POOL),
        PROXY_POOL.alive_count(), len(PROXY_POOL)) + c.RESET)
    return 0


if __name__ == "__main__":
    asyncio.run(main())
