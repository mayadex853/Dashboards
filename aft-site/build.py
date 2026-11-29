"""Build the Actor's Fast Track static site.

    python3 build.py

Writes index.html, programs/index.html, about/index.html, events/index.html.
Poster art: drop a JPG at img/posters/<slug>.jpg and rebuild; any credit without a file
automatically gets a designed title card, so the wall never has holes.
"""
import hashlib
import html
import json
from pathlib import Path

HERE = Path(__file__).parent
BOOK = "https://api.leadconnectorhq.com/widget/groups/aft"
PHONE_DISPLAY = "323-650-4072"
PHONE_TEL = "tel:+13236504072"
EMAIL = "Valorie@ActorsFastTrack.com"
SITE = "https://actorsfasttrack.com"
CHALLENGE = "https://join.theactorschallenge.com/actor"
BUNDLE = "https://aft.bookmoreactingjobs.com/home"
MASTERCLASS = "https://join.aftmasterclass.com/actor"
REVOLUTION = "https://actorrevolution.com/event"

e = html.escape

# --------------------------------------------------------------------------- credits
# (slug, title, network/venue, badge)
TV = [
    ("agents-of-shield", "Agents of S.H.I.E.L.D.", "ABC", None),
    ("castle", "Castle", "ABC", None),
    ("true-blood", "True Blood", "HBO", "Recurring"),
    ("how-i-met-your-mother", "How I Met Your Mother", "CBS", None),
    ("american-horror-story", "American Horror Story", "FX", None),
    ("glee", "Glee", "FOX", None),
    ("kickin-it", "Kickin' It", "Disney XD", "Recurring"),
    ("er", "ER", "NBC", None),
    ("desperate-housewives", "Desperate Housewives", "ABC", None),
    ("workaholics", "Workaholics", "Comedy Central", "Recurring"),
    ("90210", "90210", "The CW", None),
    ("general-hospital", "General Hospital", "ABC", "Recurring"),
    ("the-middle", "The Middle", "ABC", None),
    ("awkward", "Awkward.", "MTV", None),
    ("greek", "Greek", "ABC Family", None),
    ("doll-and-em", "Doll & Em", "HBO", None),
    ("romantically-challenged", "Romantically Challenged", "ABC", None),
    ("the-comedy-get-down", "The Comedy Get Down", "", None),
]
FILM = [
    ("resident-evil-extinction", "Resident Evil: Extinction", "Feature Film", None),
    ("hannah-montana-the-movie", "The Hannah Montana Movie", "Disney", None),
    ("henry-fool", "Henry Fool", "Feature Film", None),
    ("sex-death-and-bowling", "Sex, Death and Bowling", "Feature Film", None),
    ("a-better-life", "A Better Life", "Feature Film", None),
    ("divorce-invitation", "Divorce Invitation", "Feature Film", None),
    ("wrestling-with-alligators", "Wrestling with Alligators", "Feature Film", None),
    ("lets-scare-julie-to-death", "Let's Scare Julie to Death", "Feature Film", None),
    ("an-american-christmas-carol", "An American Christmas Carol", "Feature Film", None),
    ("pennance", "Pennance", "Feature Film", None),
    ("parasomnia", "Parasomnia", "Feature Film", None),
    ("gameday", "Gameday", "Feature Film", None),
    ("help-for-the-holidays", "Help for the Holidays", "Feature Film", None),
    ("the-wrong-nanny", "The Wrong Nanny", "Feature Film", None),
    ("sironia", "Sironia", "Feature Film", None),
    ("hurt", "Hurt", "Feature Film", None),
    ("namour", "Namour", "Feature Film", None),
]
GAMES = [
    ("dead-rising-3", "Dead Rising 3", "Video Game", None),
    ("wolfenstein-ii", "Wolfenstein II: The New Colossus", "Video Game", None),
]
STAGE = [
    ("the-crucible", "The Crucible", "Roundabout Theatre", None),
    ("the-country-boy", "The Country Boy", "Irish Rep", None),
    ("the-sweepers", "The Sweepers", "Urban Stages", None),
    ("the-queen-bees-last-stand", "The Queen Bee's Last Stand", "Urban Stages", None),
]
PALETTES = [
    ("#7a1f2b", "#26090f"), ("#1f3a6b", "#0a1226"), ("#1f5a4a", "#07201a"), ("#5a2a6b", "#1b0a23"),
    ("#8a3b17", "#2a1006"), ("#1e5560", "#08202a"), ("#8a6a17", "#2a1f06"), ("#6b1f1f", "#1a0707"),
]


def poster_exists(slug):
    return (HERE / "img" / "posters" / f"{slug}.jpg").exists()


def card(item, kind, R):
    slug, title, net, badge = item
    badge_html = f'<span class="badge">{e(badge)}</span>' if badge else ""
    if poster_exists(slug):
        sub = " · ".join(x for x in (net, badge) if x)
        return (f'<figure class="pc" tabindex="0">{badge_html}'
                f'<img src="{R}img/posters/{slug}.jpg" alt="{e(title)} poster" loading="lazy" width="260" height="390">'
                f'<figcaption class="cap"><b>{e(title)}</b><span>{e(sub or kind)}</span></figcaption></figure>')
    h = int(hashlib.md5(slug.encode()).hexdigest(), 16) % len(PALETTES)
    h1, h2 = PALETTES[h]
    longest = max(len(w) for w in title.split())
    cls = "ttl xs" if (len(title) > 24 or longest > 10) else "ttl s" if (len(title) > 13 or longest > 8) else "ttl"
    kind_txt = f"{kind} \u00b7 {badge}" if badge else kind
    return (f'<figure class="pc card" tabindex="0" style="--h1:{h1};--h2:{h2}">'
            f'<span class="net">{e(net or kind)}</span><span class="{cls}">{e(title)}</span>'
            f'<span class="kind">{e(kind_txt)}</span></figure>')


def fan(slugs, R):
    imgs = "".join(f'<img src="{R}img/posters/{x}.jpg" alt="" loading="lazy" width="260" height="390">' for x in slugs if poster_exists(x))
    return f'<div class="fan" aria-hidden="true">{imgs}</div>' if imgs else ""


def cards(items, kind, R):
    return "".join(card(i, kind, R) for i in items)


# --------------------------------------------------------------------------- shared chunks
ICON_PHONE = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.6a1 1 0 0 1-.25 1z"/></svg>'
ICON_ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
ICON_STAR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="m12 2 2.9 6.6 7.1.6-5.4 4.7 1.6 7L12 17.3 5.8 21l1.6-7L2 9.2l7.1-.6z"/></svg>'


def head(title, desc, path, R, extra=""):
    url = f"{SITE}/{path}"
    return f"""<!doctype html>
<html lang="en" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#0a0807">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Actor's Fast Track">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/img/valorie/hero.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{R}img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Oswald:wght@400;500;600&family=Playfair+Display:ital,wght@0,400;0,500;1,400;1,500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{R}assets/style.css">
{extra}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""


def nav(R, current):
    def a(key, href, label):
        cur = ' aria-current="page"' if key == current else ""
        return f'<li><a href="{R}{href}"{cur}>{label}</a></li>'
    links = a("programs", "programs/", "Programs") + a("events", "events/", "Events") + a("about", "about/", "About")
    return f"""<header class="nav" id="top">
  <div class="wrap">
    <a class="brand" href="{R or './'}" aria-label="Actor's Fast Track — home"><b>Actor's</b><i>Fast</i><span>Track</span></a>
    <ul class="links">{links}</ul>
    <div class="nav-cta">
      <a class="tel" href="{PHONE_TEL}">{ICON_PHONE}{PHONE_DISPLAY}</a>
      <a class="btn btn-gold btn-sm" href="{BOOK}" target="_blank" rel="noopener">Book a Free Call</a>
      <button class="burger" aria-label="Menu" aria-expanded="false"><span></span></button>
    </div>
  </div>
</header>
<nav class="drawer" aria-label="Menu">
  <a class="dl" href="{R}programs/">Programs</a>
  <a class="dl" href="{R}events/">Events</a>
  <a class="dl" href="{R}about/">About</a>
  <a class="btn btn-gold" href="{BOOK}" target="_blank" rel="noopener">Book a Free Call</a>
  <a class="tel" href="{PHONE_TEL}">{ICON_PHONE}{PHONE_DISPLAY}</a>
</nav>
"""


def final_cta(R, h="Roll camera on <em>your</em> career."):
    return f"""<section class="sec final">
  <div class="wrap rv">
    <span class="eyebrow center">Your next scene</span>
    <h2 class="h1">{h}</h2>
    <p>A conversation with our team about where you are, where you want to be, and which path gets you there fastest. There is no charge for the call.</p>
    <a class="btn btn-gold" href="{BOOK}" target="_blank" rel="noopener">Book Your Free Call {ICON_ARROW}</a>
    <span class="ph">or call us in L.A. &middot; <a href="{PHONE_TEL}">{PHONE_DISPLAY}</a></span>
  </div>
</section>
"""


def footer(R):
    return f"""<footer class="site">
  <div class="wrap">
    <div class="fgrid">
      <div>
        <a class="brand" href="{R or './'}" aria-label="Actor's Fast Track — home"><b>Actor's</b><i>Fast</i><span>Track</span></a>
        <p style="margin-top:18px">Founded by working actress Valorie Hubbard. Our mission: change the world one actor at a time.</p>
        <a class="btn btn-gold btn-sm" style="margin-top:8px" href="{BOOK}" target="_blank" rel="noopener">Book a Free Call</a>
      </div>
      <div>
        <h5>Explore</h5>
        <ul>
          <li><a href="{R}programs/">Programs</a></li>
          <li><a href="{R}events/">Events</a></li>
          <li><a href="{R}about/">About Valorie</a></li>
          <li><a href="{R}about/#credits">Credits</a></li>
        </ul>
      </div>
      <div>
        <h5>Watch &amp; Listen</h5>
        <ul>
          <li><a href="{SITE}/podcast/">Podcast</a></li>
          <li><a href="{SITE}/liveshow/">Live Show</a></li>
          <li><a href="{SITE}/calendar/">Calendar</a></li>
          <li><a href="{SITE}/blog/">AFT World Blog</a></li>
        </ul>
      </div>
      <div>
        <h5>Connect</h5>
        <ul>
          <li><a href="{PHONE_TEL}">{PHONE_DISPLAY}</a></li>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li><a href="https://www.facebook.com/groups/ILoveActors/" target="_blank" rel="noopener">Facebook Group</a></li>
          <li><a href="https://www.instagram.com/valoriehubbard/" target="_blank" rel="noopener">Instagram</a></li>
          <li><a href="https://www.youtube.com/@ActorsFastTrack" target="_blank" rel="noopener">YouTube</a></li>
          <li><a href="https://www.tiktok.com/@actorsfasttrack" target="_blank" rel="noopener">TikTok</a></li>
        </ul>
      </div>
    </div>
    <div class="legal">
      <span>&copy; 2026 Actor's Fast Track &middot; Los Angeles, CA</span>
      <span><a href="{SITE}/privacy-policy">Privacy</a> &nbsp;&middot;&nbsp; <a href="{SITE}/terms-of-service/">Terms</a> &nbsp;&middot;&nbsp; <a href="{SITE}/disclaimer/">Disclaimer</a> &nbsp;&middot;&nbsp; <a href="https://actor.aftaffiliates.com/join">Affiliates</a></span>
    </div>
  </div>
</footer>
<div class="mbar">
  <a class="btn btn-gold" href="{BOOK}" target="_blank" rel="noopener">Book a Free Call</a>
  <a class="btn btn-ghost" href="{PHONE_TEL}" aria-label="Call {PHONE_DISPLAY}">Call</a>
</div>
<script src="{R}assets/site.js"></script>
</body>
</html>
"""


def ticker_row(words, rev=False):
    items = "".join(f"<b>{e(w)}</b>" for w in words)
    return f'<div class="marq"><div class="tr{" back" if rev else ""}" data-loop>{items}</div></div>'


# --------------------------------------------------------------------------- HOME
def home():
    R = ""
    ld = json.dumps({
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "Organization", "name": "Actor's Fast Track", "url": SITE, "telephone": "+1-323-650-4072",
             "email": EMAIL, "founder": {"@type": "Person", "name": "Valorie Hubbard"},
             "address": {"@type": "PostalAddress", "addressLocality": "Los Angeles", "addressRegion": "CA", "addressCountry": "US"}},
            {"@type": "Person", "name": "Valorie Hubbard", "jobTitle": "Actress and acting business coach",
             "url": f"{SITE}/about/", "worksFor": {"@type": "Organization", "name": "Actor's Fast Track"}},
        ]})
    extra = f'<script type="application/ld+json">{ld}</script>\n'
    out = head("Actor's Fast Track | Acting Career Coaching in Los Angeles",
               "Valorie Hubbard, a working actress with 30 years of TV, film and stage credits, coaches actors to build a real business and book real roles. Book a free call: 323-650-4072.",
               "", R, extra)
    out += nav(R, "home")
    out += f"""<main id="main">
<section class="hero">
  <div class="beam"></div>
  <div class="wrap hero-grid">
    <div>
      <span class="eyebrow rv">Los Angeles &middot; Working actress &middot; 30 years</span>
      <h1 class="h1 rv d1">Waiting is not a <em>business plan.</em></h1>
      <p class="lead rv d2">I'm Valorie Hubbard, a working actress with credits across TV, film, stage and games. I built Actor's Fast Track to help actors stop waiting on an agent and start booking <strong>real</strong> roles. Faster.</p>
      <div class="hero-cta rv d3">
        <a class="btn btn-gold" href="{BOOK}" target="_blank" rel="noopener">Book a Free Call {ICON_ARROW}</a>
        <a class="btn btn-ghost" href="#credits">See the credits</a>
      </div>
      <div class="hero-meta rv d3"><span>Free strategy call</span><span>Live online programs</span><span>323-650-4072</span></div>
    </div>
    <div class="portrait rv d2">
      <div class="halo"></div><div class="halo two"></div>
      <div class="frame"><img src="img/valorie/hero.jpg" alt="Valorie Hubbard, actress and founder of Actor's Fast Track" width="900" height="1350" fetchpriority="high"></div>
      <div class="tag"><b>Valorie Hubbard</b><span>Actress &middot; Coach &middot; Founder</span></div>
    </div>
  </div>
  <div class="slate"><i class="rec"></i> Scene 1 &middot; Take 1 &middot; Your career</div>
  <div class="bars b"><span>Actor's Fast Track</span><span>Los Angeles, CA</span></div>
</section>

<div class="ticker" aria-label="As seen on">
  <div class="ticker-in"><div class="ticker-k">As seen on</div>
  {ticker_row(["ABC", "HBO", "FOX", "FX", "CBS", "NBC", "The CW", "MTV", "Disney", "Comedy Central", "Roundabout Theatre", "Urban Stages"])}</div>
</div>

<section class="sec" id="credits">
  <div class="wrap sec-head rv">
    <span class="eyebrow center">Now playing</span>
    <h2 class="h2">Thirty years of <em>real</em> credits.</h2>
    <p>TV, film, stage and games. This is the kind of work she teaches actors to go after, and the proof it can be done. Hover a poster for the credit.</p>
  </div>
  <div class="pw rv">
    <div class="pw-label">Television</div>
    <div class="pw-row"><div class="tr" data-loop>{cards(TV, "Television", R)}</div></div>
    <div class="pw-label" style="margin-top:14px">Film &amp; Games</div>
    <div class="pw-row back"><div class="tr" data-loop>{cards(FILM[:8] + GAMES + FILM[8:], "Film", R)}</div></div>
  </div>
  <div class="wrap center rv" style="margin-top:46px"><a class="btn btn-ghost" href="about/#credits">Full credits {ICON_ARROW}</a></div>
</section>

<section class="sec" style="padding-top:0">
  <div class="wrap">
    <div class="facts rv">
      <div class="fact"><b>30+</b><span>Years as a working actor</span></div>
      <div class="fact"><b>1000s</b><span>Of actors coached</span></div>
      <div class="fact"><b>323</b><span>Los Angeles based</span></div>
      <div class="fact"><b>$0</b><span>To book your first call</span></div>
    </div>
  </div>
</section>

<section class="sec" style="background:linear-gradient(180deg,var(--ink),var(--ink2) 50%,var(--ink))">
  <div class="wrap">
    <div class="sec-head rv">
      <span class="eyebrow center">The Fast Track method</span>
      <h2 class="h2">Every great career runs on <em>three acts.</em></h2>
      <p>Talent gets you in the room. A system keeps you working. Here is how Actor's Fast Track builds one.</p>
    </div>
    <div class="acts">
      <article class="act rv"><span class="n">I</span><span class="k">Act One</span><h3>Write the business plan</h3><p>Every actor who joins gets one. Your career is a business like any other, and a business without a plan is just hoping.</p></article>
      <article class="act rv d1"><span class="n">II</span><span class="k">Act Two</span><h3>Skip the line</h3><p>Stop waiting for permission. Learn to go directly to the people who hire: the drop-off, the pitch, the brand that says &ldquo;I'm a star.&rdquo;</p></article>
      <article class="act rv d2"><span class="n">III</span><span class="k">Act Three</span><h3>Book real work</h3><p>Real TV. Real film. Real plays. Not student films you never see, or web series that go nowhere.</p></article>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head rv">
      <span class="eyebrow center">Choose your role</span>
      <h2 class="h2">Start free. <em>Go all in</em> when you're ready.</h2>
      <p>Every path leads to the same place: you, working. Pick the one that fits where you are today.</p>
    </div>
    <div class="ladder">
      <a class="step rv" href="{CHALLENGE}" target="_blank" rel="noopener"><span class="lv">Free &middot; 5 days</span><h3>The Booked &amp; Busy Challenge</h3><p>Master your pitch and get more auditions in five days.</p><span class="go">Join free &rarr;</span></a>
      <a class="step rv d1" href="{BUNDLE}" target="_blank" rel="noopener"><span class="lv">Free resources</span><h3>The Actor's Biz Bundle</h3><p>Four power-packed resources to land agents who fight for you and build a brand that books.</p><span class="go">Download &rarr;</span></a>
      <a class="step hot rv d2" href="events/"><span class="pill">Next up</span><span class="lv">Live &middot; Jan 29&ndash;31, 2027</span><h3>Actor Revolution: The Event</h3><p>Three days with industry guests. Tickets from $97.</p><span class="go">Get your ticket &rarr;</span></a>
      <a class="step rv d3" href="programs/"><span class="lv">12-month programs</span><h3>Breakthrough &amp; A-Lister Tracks</h3><p>Mentorship, masterminds and private work with Valorie herself.</p><span class="go">See programs &rarr;</span></a>
    </div>
  </div>
</section>

<section class="sec" style="background:var(--ink2)">
  <div class="wrap">
    <div class="sec-head rv">
      <span class="eyebrow center">The reviews are in</span>
      <h2 class="h2">From actors who <em>stopped waiting.</em></h2>
    </div>
    <div class="reviews">
      <figure class="rev rv" style="margin:0"><q>I wasted too many years sitting by the phone waiting for outside forces to build my career. AFT showed me that I was the only force that was going to build my career.</q><footer><img src="img/valorie/t-bryan.jpg" alt="Bryan Coffee" loading="lazy" width="52" height="52"><div><b>Bryan Coffee</b><span>Actor</span></div></footer></figure>
      <figure class="rev rv d1" style="margin:0"><q>2 years ago I was sitting sadly on my ass feeling sorry for myself. Just this past MONTH I booked a TV show, a play and a VO job.</q><footer><img src="img/valorie/t-kristina.jpg" alt="Kristina Mueller" loading="lazy" width="52" height="52"><div><b>Kristina Mueller</b><span>Actor</span></div></footer></figure>
      <figure class="rev rv d2" style="margin:0"><q>I have gone from struggling and debating quitting acting to knowing 100% this is my true path, and now it is finally happening.</q><footer><img src="img/valorie/t-mark.jpg" alt="Mark Haldor" loading="lazy" width="52" height="52"><div><b>Mark Haldor</b><span>Actor</span></div></footer></figure>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="event rv">
      <span class="eyebrow center">Now booking</span>
      <h2>Actor Revolution: <em>The Event</em></h2>
      <div class="when">January 29&ndash;31, 2027 &nbsp;&bull;&nbsp; Live Online &nbsp;&bull;&nbsp; Tickets from $97</div>
      <p>Waiting is not a business plan. Three days of insight from industry guests, built for actors who are done waiting.</p>
      <a class="btn btn-gold" href="{REVOLUTION}" target="_blank" rel="noopener">Get Your Ticket {ICON_ARROW}</a>
    </div>
  </div>
</section>
{final_cta(R)}
</main>
"""
    out += footer(R)
    return out


# --------------------------------------------------------------------------- PROGRAMS
def programs():
    R = "../"
    out = head("Programs | Breakthrough Track & A-Lister Track | Actor's Fast Track",
               "Two 12-month acting career programs with Valorie Hubbard: the Breakthrough Track and the private A-Lister Track. Book a free call to find your fit.",
               "programs/", R)
    out += nav(R, "programs")
    out += f"""<main id="main">
<section class="phero">
  <div class="wrap">
    <span class="eyebrow center">Programs</span>
    <h1 class="h1 rv">Choose your <em>role.</em></h1>
    <p class="lead rv d1">Two ways to work with Valorie for twelve months. One gives you the system and the community. The other gives you Valorie. Not sure which is yours? Book a free call and we'll point you to the right one.</p>
    <div class="hero-cta rv d2" style="justify-content:center;margin-top:32px"><a class="btn btn-gold" href="{BOOK}" target="_blank" rel="noopener">Book a Free Call {ICON_ARROW}</a></div>
  </div>
</section>

<section class="sec" style="padding-top:20px">
  <div class="wrap">
    <article class="track rv">
      <div class="t-art" style="--art:radial-gradient(90% 80% at 20% 10%,#3f6b3a,#16301a 60%,#0a1a0c)">
        {fan(["agents-of-shield","true-blood","american-horror-story"], R)}
        <svg class="star" viewBox="0 0 64 64" fill="none" stroke="#f5dc94" stroke-width="2.5" stroke-linecap="round" aria-hidden="true"><path d="M32 58V30"/><path d="M32 34C32 22 22 14 8 14c0 12 8 20 24 20z"/><path d="M32 28c0-10 8-18 24-18 0 12-8 20-24 20"/></svg>
        <span class="lv">12-month program</span>
        <div class="big">Breakthrough<em>Track</em></div>
      </div>
      <div class="t-body">
        <span class="tag-l">The system + the community</span>
        <h3>Everything you need to run your acting career like a business.</h3>
        <p>An exclusive 12-month program built to move you forward: mentorship, resources and opportunities that elevate your craft and open doors in the industry.</p>
        <ul class="checks">
          <li><span><b>24 two-hour Mastermind sessions</b> led by Valorie. Learn from industry experts, share experiences, expand your network.</span></li>
          <li><span><b>12 two-hour Content Creation Masterminds</b> to master compelling content that showcases your unique talents.</span></li>
          <li><span><b>Actors Biz School:</b> 15+ courses and workbooks on branding, actor tech, marketing, sales, agent relationships, pitching, running your acting business and auditioning like a pro.</span></li>
          <li><span><b>Industry database + community</b> through Skool.</span></li>
        </ul>
        <a class="btn btn-gold" href="{BOOK}" target="_blank" rel="noopener">Is this my track? Let's talk {ICON_ARROW}</a>
      </div>
    </article>

    <article class="track flip rv">
      <div class="t-art" style="--art:radial-gradient(90% 80% at 80% 10%,#8a2b1a,#3a0f0a 60%,#140605)">
        {fan(["resident-evil-extinction","henry-fool","hannah-montana-the-movie"], R)}
        <svg class="star" viewBox="0 0 24 24" aria-hidden="true"><path fill="#f5dc94" d="m12 2 2.9 6.6 7.1.6-5.4 4.7 1.6 7L12 17.3 5.8 21l1.6-7L2 9.2l7.1-.6z"/></svg>
        <span class="lv">12-month &middot; Spotlight Circle</span>
        <div class="big">A-Lister<em>Track</em></div>
      </div>
      <div class="t-body">
        <span class="tag-l">Private. Personal. Valorie.</span>
        <h3>Comprehensive, personalized attention for actors who want to fast-track.</h3>
        <p>An intensive 12-month journey working alongside Valorie herself, with the entire Breakthrough Track included.</p>
        <ul class="checks">
          <li><span><b>18 private sessions</b> with Valorie, plus ongoing email and text support.</span></li>
          <li><span><b>The full Breakthrough Track,</b> every tool in the kit.</span></li>
          <li><span><b>Onboarding group session</b> with Valorie to set your direction.</span></li>
          <li><span><b>Two-day exclusive virtual retreats</b> packed with strategy and inspiration.</span></li>
          <li><span><b>Complimentary special guest entrance</b> to all Actor's Fast Track events.</span></li>
          <li><span><b>Accountability calls</b> to keep you moving.</span></li>
        </ul>
        <a class="btn btn-gold" href="{BOOK}" target="_blank" rel="noopener">Apply for a call {ICON_ARROW}</a>
      </div>
    </article>
  </div>
</section>

<section class="sec" style="background:var(--ink2)">
  <div class="wrap">
    <div class="sec-head rv"><span class="eyebrow center">Side by side</span><h2 class="h2">What's in <em>each track.</em></h2></div>
    <div class="compare-wrap rv"><table class="compare">
      <thead><tr><th>What you get</th><th>Breakthrough</th><th>A-Lister</th></tr></thead>
      <tbody>
        <tr><td>24 two-hour Mastermind group sessions</td><td class="y">Included</td><td class="y">Included</td></tr>
        <tr><td>12 two-hour Content Creation Masterminds</td><td class="y">Included</td><td class="y">Included</td></tr>
        <tr><td>Actors Biz School (15+ courses &amp; workbooks)</td><td class="y">Included</td><td class="y">Included</td></tr>
        <tr><td>Industry database + Skool community</td><td class="y">Included</td><td class="y">Included</td></tr>
        <tr><td>18 private sessions with Valorie</td><td class="n">&mdash;</td><td class="y">Included</td></tr>
        <tr><td>Ongoing email &amp; text support</td><td class="n">&mdash;</td><td class="y">Included</td></tr>
        <tr><td>Onboarding group session with Valorie</td><td class="n">&mdash;</td><td class="y">Included</td></tr>
        <tr><td>Two-day exclusive virtual retreats</td><td class="n">&mdash;</td><td class="y">Included</td></tr>
        <tr><td>Complimentary guest entrance to all AFT events</td><td class="n">&mdash;</td><td class="y">Included</td></tr>
        <tr><td>Accountability calls</td><td class="n">&mdash;</td><td class="y">Included</td></tr>
      </tbody></table></div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head rv"><span class="eyebrow center">Not ready for twelve months?</span><h2 class="h2">Start <em>here.</em></h2><p>Try the method first. These are the doors in.</p></div>
    <div class="ladder three">
      <a class="step rv" href="{CHALLENGE}" target="_blank" rel="noopener"><span class="lv">Free &middot; 5 days</span><h3>The Booked &amp; Busy Challenge</h3><p>Master your pitch and get more auditions.</p><span class="go">Join free &rarr;</span></a>
      <a class="step rv d1" href="{BUNDLE}" target="_blank" rel="noopener"><span class="lv">Free resources</span><h3>The Actor's Biz Bundle</h3><p>Every bundle gets a free Actor Vision Call.</p><span class="go">Download &rarr;</span></a>
      <a class="step hot rv d2" href="../events/"><span class="pill">Next up</span><span class="lv">Live &middot; Jan 29&ndash;31, 2027</span><h3>Actor Revolution</h3><p>Three days with industry guests. Tickets from $97.</p><span class="go">Details &rarr;</span></a>
    </div>
  </div>
</section>

<section class="sec" style="background:var(--ink2)">
  <div class="wrap">
    <div class="sec-head rv"><span class="eyebrow center">Questions</span><h2 class="h2">Before you <em>book.</em></h2></div>
    <div class="faq rv">
      <details><summary>Is the first call really free?</summary><p>Yes. There is no charge for the call. It's a conversation about where you are, where you want to go, and which program or event fits.</p></details>
      <details><summary>Do I need an agent first?</summary><p>No. A big part of Actor's Fast Track is learning to go directly to the people who hire, so your career isn't waiting on anyone's permission.</p></details>
      <details><summary>How long are the programs?</summary><p>Both the Breakthrough Track and the A-Lister Track are 12-month programs.</p></details>
      <details><summary>What does it cost?</summary><p>We'll walk you through investment details on your free call, so you can see exactly what's included before deciding anything.</p></details>
    </div>
  </div>
</section>
{final_cta(R, "Ready for your <em>close-up?</em>")}
</main>
"""
    out += footer(R)
    return out


# --------------------------------------------------------------------------- ABOUT
def about():
    R = "../"
    out = head("About Valorie Hubbard | Actor's Fast Track",
               "The five lessons from 30 years as a working actress that became the Actor's Fast Track system. See Valorie Hubbard's TV, film, stage and game credits.",
               "about/", R)
    out += nav(R, "about")
    out += f"""<main id="main">
<section class="phero left">
  <div class="wrap ph-grid">
    <div>
      <span class="eyebrow">About Valorie</span>
      <h1 class="h1 rv">Five light bulbs. <em>One system.</em></h1>
      <p class="lead rv d1">When people ask how Actor's Fast Track came to be, I tell them it was five big insights over the first 30 years of my acting career. Together they became a system that has helped thousands of actors book <strong>real</strong> TV, <strong>real</strong> film and <strong>real</strong> plays.</p>
      <div class="hero-cta rv d2" style="margin-top:30px"><a class="btn btn-gold" href="{BOOK}" target="_blank" rel="noopener">Talk to a Coach {ICON_ARROW}</a><a class="btn btn-ghost" href="#credits">See her credits</a></div>
    </div>
    <div class="portrait rv d1">
      <div class="halo"></div><div class="halo two"></div>
      <div class="frame"><img src="../img/valorie/hero.jpg" alt="Valorie Hubbard" width="900" height="1350"></div>
    </div>
  </div>
</section>

<section class="sec" style="padding-top:10px">
  <div class="wrap">
    <article class="scene rv"><div class="num">1</div><div>
      <span class="lbl">Bulb one</span>
      <h3>Skip the agent. <em>Go directly to the customer.</em></h3>
      <div class="txt">
        <p>I went to one of the top acting schools in the country and did everything I was told. I got an agent right out of school and moved to New York. Every time I asked him to get me an audition for a play, he said the same thing: &ldquo;You don't have the name.&rdquo; Every. Single. Time.</p>
        <p>Then the Roundabout Theatre announced <em>The Crucible</em>, and I knew, deep in my heart, that I was Mercy Lewis. So I took my headshot and resume and went straight to the casting director.</p>
        <blockquote>Got the audition. Got the gig.</blockquote>
        <p>In AFT parlance, that's a &ldquo;drop off,&rdquo; and it's something I teach every client. Want to learn how to do it the right way?</p>
        <a class="btn btn-ghost btn-sm" href="{BOOK}" target="_blank" rel="noopener">Book a free call</a>
      </div></div></article>

    <article class="scene rv"><div class="num">2</div><div>
      <span class="lbl">Bulb two</span>
      <h3>Why don't actors have <em>business plans?</em></h3>
      <div class="txt">
        <p>Twenty years ago my husband was opening a coffee bar in New York. To get a loan, the bank asked one question: &ldquo;Do you have a business plan?&rdquo; He did, and he got the money.</p>
        <p>Meanwhile I was watching my contemporaries chase gigs haphazardly, bouncing from thing to thing with no coherent process for landing the next one. A light bulb went off: if business owners need a plan to succeed, why don't actors?</p>
        <blockquote>Your acting career is a business. You can't build a business that works without a plan.</blockquote>
        <p>That's why every actor who comes to Actor's Fast Track gets one.</p>
      </div></div></article>

    <article class="scene rv"><div class="num">3</div><div>
      <span class="lbl">Bulb three</span>
      <h3>The actor is <em>the boss.</em></h3>
      <div class="txt">
        <p>I moved to L.A. at 40. One of my first nights there, my husband got a little tipsy with a guy we'd just met, who told me I'd made the biggest mistake of my life by moving to town at the old, worn-out, haggard age of&hellip; 40.</p>
        <p>Five years later I was shooting <em>True Blood</em> and <em>The Hannah Montana Movie</em>, and featured in a film with Billy Bob Thornton, all at the same time. Suddenly that same guy was begging me to be in his web series.</p>
        <blockquote>To succeed, you have to know you're in charge.</blockquote>
        <p>Don't fixate on your competition or get derailed by what everyone says. Listen to yourself, work your tail off, and know that being smart can get you what you're looking for.</p>
        <a class="btn btn-gold btn-sm" href="{BOOK}" target="_blank" rel="noopener">I'm ready to talk to a coach</a>
      </div></div></article>

    <article class="scene rv"><div class="num">4</div><div>
      <span class="lbl">Bulb four</span>
      <h3>Actors are <em>entrepreneurs.</em></h3>
      <div class="txt">
        <p>One of the biggest lies actors are told is that success is luck: being in the right place at the right time. I call it what it is. Actors are business owners, and like any entrepreneur, success comes from knowing what works, what doesn't, working your tail off, and knowing where the people you want to connect with are hanging out.</p>
        <blockquote>You're not just an actor. You're so much more.</blockquote>
      </div></div></article>

    <article class="scene rv"><div class="num">5</div><div>
      <span class="lbl">Bulb five</span>
      <h3>Actors never think <em>about money.</em></h3>
      <div class="txt">
        <p>A few years after I started AFT, I attended an entrepreneurial conference with about 1,000 business owners. I was likely the only one in the acting business. At the microphone, a big-name coach asked what problem I solve for my customers. I said, &ldquo;They think if they had an agent, all their problems would be solved.&rdquo; She asked, &ldquo;Well, where's the money in that? Don't actors want to make money?&rdquo;</p>
        <p>So many actors think about roles but not money. They believe that working for free will eventually lead to paid work. It might, but I don't know about you: I gotta eat.</p>
        <blockquote>Business owners are always thinking about the bottom line and hustling to get money in the door.</blockquote>
        <a class="btn btn-gold btn-sm" href="{BOOK}" target="_blank" rel="noopener">Talk to a coach, it's free</a>
      </div></div></article>
  </div>
</section>

<section class="sec" id="credits" style="background:linear-gradient(180deg,var(--ink),var(--ink2))">
  <div class="wrap">
    <div class="sec-head rv">
      <span class="eyebrow center">The credits</span>
      <h2 class="h2">Roll the <em>credits.</em></h2>
      <p>Selected work across television, film, games and stage. Hover a poster for the credit.</p>
    </div>
    <div class="cred-block rv"><header><h3>On <em>Television</em></h3><small>{len(TV)} credits</small></header><div class="cg">{cards(TV, "Television", R)}</div></div>
    <div class="cred-block rv"><header><h3>On the <em>Big Screen</em></h3><small>{len(FILM)} credits</small></header><div class="cg">{cards(FILM, "Feature Film", R)}</div></div>
    <div class="cred-block rv"><header><h3>In the <em>Game</em></h3><small>Voice &amp; performance</small></header><div class="cg">{cards(GAMES, "Video Game", R)}</div></div>
    <div class="cred-block rv"><header><h3>On <em>Stage</em></h3><small>New York theatre</small></header><div class="cg">{cards(STAGE, "Theatre", R)}</div></div>
    <div class="roll rv" aria-label="Credit notes">
      <div><h4>Recurring roles</h4><ul><li>Kickin' It</li><li>Workaholics</li><li>General Hospital</li><li>True Blood</li></ul></div>
      <div><h4>Games</h4><ul><li>Dead Rising 3</li><li>Wolfenstein II: The New Colossus</li></ul></div>
      <div><h4>Stage</h4><ul><li>The Crucible <span>Roundabout Theatre</span></li><li>The Country Boy <span>Irish Rep</span></li><li>The Sweepers <span>Urban Stages</span></li><li>The Queen Bee's Last Stand <span>Urban Stages</span></li></ul></div>
    </div>
  </div>
</section>
{final_cta(R, "Your credits are <em>next.</em>")}
</main>
"""
    out += footer(R)
    return out


# --------------------------------------------------------------------------- EVENTS
def events():
    R = "../"
    out = head("Events | Actor Revolution 2027 & Masterclass | Actor's Fast Track",
               "Live events for working and aspiring actors: Actor Revolution (Jan 29-31, 2027), the AFT Masterclass, Pitch Fest and the free 5-day Booked & Busy Challenge.",
               "events/", R)
    out += nav(R, "events")
    out += f"""<main id="main">
<section class="phero">
  <div class="wrap">
    <span class="eyebrow center">Events</span>
    <h1 class="h1 rv">Get in the <em>room.</em></h1>
    <p class="lead rv d1">Live events with industry guests, hosted by Valorie. Insight, access and momentum, in a weekend.</p>
  </div>
</section>

<section class="sec" style="padding-top:10px">
  <div class="wrap">
    <div class="event rv">
      <span class="eyebrow center">Now booking</span>
      <h2>Actor Revolution: <em>The Event</em></h2>
      <div class="when">January 29&ndash;31, 2027 &nbsp;&bull;&nbsp; Live Online &nbsp;&bull;&nbsp; Tickets from $97</div>
      <p>Waiting is not a business plan. Three days where you get tons of insight from industry guests, built for actors who are done waiting.</p>
      <a class="btn btn-gold" href="{REVOLUTION}" target="_blank" rel="noopener">Get Your Ticket {ICON_ARROW}</a>
    </div>
  </div>
</section>

<section class="sec" style="padding-top:0">
  <div class="wrap">
    <div class="ev-grid">
      <article class="ev rv"><span class="k">Masterclass</span><h3>The AFT Masterclass</h3><p>The no-BS masterclass for actors who want to work now.</p><a class="btn btn-ghost btn-sm" href="{MASTERCLASS}" target="_blank" rel="noopener">Reserve your seat {ICON_ARROW}</a></article>
      <article class="ev rv d1"><span class="k">Pitch Fest</span><h3>Actor's Pitch Fest</h3><p>Land agents. Get signed. Get paid.</p><a class="btn btn-ghost btn-sm" href="{BOOK}" target="_blank" rel="noopener">Ask about the next one {ICON_ARROW}</a></article>
    </div>
  </div>
</section>

<section class="sec" style="background:var(--ink2)">
  <div class="wrap">
    <div class="sec-head rv"><span class="eyebrow center">Start free</span><h2 class="h2">Not ready to buy a ticket? <em>Start here.</em></h2></div>
    <div class="ev-grid" style="margin-bottom:34px">
      <article class="ev free rv"><span class="k">Free &middot; 5 days</span><h3>Booked &amp; Busy: the 5-Day Challenge</h3><p>Master your pitch and get more auditions. Actors, stop waiting and start booking.</p><a class="btn btn-gold btn-sm" href="{CHALLENGE}" target="_blank" rel="noopener">Join the free challenge {ICON_ARROW}</a></article>
      <article class="ev free rv d1"><span class="k">Free resources</span><h3>The Actor's Biz Bundle</h3><p>Four power-packed resources to land agents who fight for you, build a brand that says &ldquo;I'm a star,&rdquo; and command attention. Every bundle gets a free Actor Vision Call.</p><a class="btn btn-gold btn-sm" href="{BUNDLE}" target="_blank" rel="noopener">Download the bundle {ICON_ARROW}</a></article>
    </div>
    <div class="bundle rv"><img src="../img/bundle.png" alt="The Actor's Biz Bundle: Rule Breakers book, agent guide, headshot notes and brand guide" loading="lazy" width="1080" height="382"><div><span class="eyebrow">Inside the bundle</span><h3 class="h3" style="margin:14px 0">Everything an actor needs to <em>look booked.</em></h3><p class="sub">The Rule Breakers book, a guide to getting or activating a great agent, headshot notes and a 10-days-to-a-booking-ready-brand plan.</p></div></div>
  </div>
</section>
{final_cta(R, "Want it <em>all?</em> Let's talk.")}
</main>
"""
    out += footer(R)
    return out


def write(path, content):
    p = HERE / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")
    print("wrote", path, len(content))


if __name__ == "__main__":
    (HERE / "img").mkdir(exist_ok=True)
    (HERE / "img" / "favicon.svg").write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#0a0807"/>'
        '<path fill="#e3bb5c" d="m32 10 6.2 14 15.2 1.3-11.5 10 3.4 15L32 42.4 18.7 50.3l3.4-15-11.5-10L25.8 24z"/></svg>')
    write("index.html", home())
    write("programs/index.html", programs())
    write("about/index.html", about())
    write("events/index.html", events())
