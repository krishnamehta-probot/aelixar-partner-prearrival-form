"""v5: the client's V5 content (Aether_Connect_BMO_Onboarding_V5.html) in our two designs.
   v5/blue  = the v4 'glass card on colour' system     v5/apple = the v2 Apple-style system
   Both share steps.html + app.js; each keeps its own CSS, top bar, tracker and finish screen."""
import pathlib, re, shutil, sys

ROOT = pathlib.Path(r"c:\Users\krish\Desktop\Aelixar\10_web\partner-prearrival-form")
HERE = pathlib.Path(__file__).parent
STEPS = (HERE / "steps.html").read_text(encoding="utf-8")
JS = (HERE / "app.js").read_text(encoding="utf-8")


def style_of(path):
    s = path.read_text(encoding="utf-8")
    css = s[s.index("<style>\n") + 8:s.index("</style>")]
    # step titles become h2 (the hero holds the page's h1)
    css = css.replace(".step-head h1", ".step-head .step-title").replace(".done h1", ".done .step-title")
    return css


SPRITE = """<svg width="0" height="0" style="position:absolute" aria-hidden="true">
  <symbol id="i-check" viewBox="0 0 24 24"><path d="M20 6 9 17l-5-5"/></symbol>
  <symbol id="i-next" viewBox="0 0 24 24"><path d="M5 12h14"/><path d="m13 6 6 6-6 6"/></symbol>
  <symbol id="i-back" viewBox="0 0 24 24"><path d="M19 12H5"/><path d="m11 18-6-6 6-6"/></symbol>
  <symbol id="i-down" viewBox="0 0 24 24"><path d="m6 9 6 6 6-6"/></symbol>
  <symbol id="i-out" viewBox="0 0 24 24"><path d="M7 17 17 7"/><path d="M8.5 7H17v8.5"/></symbol>
  <symbol id="i-shield" viewBox="0 0 24 24"><path d="M12 3 5 6v5.5c0 4.3 2.9 8 7 9.5 4.1-1.5 7-5.2 7-9.5V6z"/><path d="m9 12 2.2 2.2L15.5 10"/></symbol>
  <symbol id="i-alert" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 7.5v5.5"/><path d="M12 16.5h.01"/></symbol>
  <symbol id="i-info" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 11v5.5"/><path d="M12 7.5h.01"/></symbol>
  <symbol id="i-lock" viewBox="0 0 24 24"><rect x="5" y="10.5" width="14" height="10" rx="2"/><path d="M8 10.5V7.5a4 4 0 0 1 8 0v3"/></symbol>
</svg>"""

HEAD_COMMENT = """<!--
  AETHER CONNECT + BMO · PRE-ARRIVAL REQUEST · v5 PROTOTYPE (UMM, 17 Dec 2026)
  Content: the client's "Aether_Connect_BMO_Onboarding_V5.html", word for word, in this design.
  It is a 3-step request (about you, arrival, review) with no ID numbers or uploads, so it no
  longer matches the live partner form's fields. Field names and dev notes: HANDOFF.md.
  Logos: the official Aether Connect and BMO SVGs (Aether Connect brand assets), margins trimmed.
-->"""

HERO_TEXT = """    <p class="hero-eyebrow"><i class="dot" aria-hidden="true"></i>A smoother start in Canada</p>
    <h1 class="hero-title" id="hero-title">Your new life<br><em>starts here.</em></h1>
    <p class="hero-intro">Set up your banking before you arrive in Canada, with guidance from Aether Connect.</p>"""
NOTE_B = "Guidance, from application to arrival"
NOTE_P = "Banking products and approvals are provided by BMO. Aether Connect supports your onboarding journey."

FOOT = """<footer class="foot">
  <div class="foot-in">
    <p class="foot-q">Questions? <a href="mailto:care@aetherconnect.ai">Contact our support team</a></p>
    <p class="foot-note">Aether Connect provides application assistance, not banking services. BMO banking products and approval decisions are provided by Bank of Montreal. &nbsp;·&nbsp; <a href="https://aetherconnect.ai/terms-of-service/">Terms</a></p>
  </div>
</footer>"""


def proto(current, blue_href, apple_href):
    b = ' aria-current="page"' if current == "blue" else ""
    a = ' aria-current="page"' if current == "apple" else ""
    return f"""<!-- PROTOTYPE ONLY: remove this strip in production -->
<div class="proto" role="note">
  <span><b>Design prototype</b> · nothing is sent</span>
  <span class="proto-opts">Option: <a href="{blue_href}"{b}>1 · Blue</a><a href="{apple_href}"{a}>2 · Apple style</a></span>
</div>"""


# ═══════════════════════════════ BLUE ═══════════════════════════════
BLUE_CSS_ADD = """
/* ═════ v5 additions: V5 content in the glass-card-on-colour design ═════ */
a.nav-help{text-decoration:none}
/* Aether Connect | BMO, white on the colour (sizes follow V5: BMO about 0.8 of the Aether Connect height) */
.brand-logos{gap:14px;text-decoration:none}
.brand-logos img{display:block;width:auto;flex:none}
.logo-ac{height:38px}
.logo-bmo{height:31px}
.brand-sep{flex:none;width:1px;height:30px;background:rgba(255,255,255,.32)}
@media (max-width:479px){.brand-logos{gap:11px}.logo-ac{height:30px}.logo-bmo{height:24px}.brand-sep{height:24px}}
.nav-right{display:flex;align-items:center;gap:16px;flex:none}
.nav-q{font-size:13.5px;font-weight:500;color:rgba(255,255,255,.8)}
@media (max-width:767px){.nav-q{display:none}}
.proto-opts{display:inline-flex;align-items:center;gap:4px}
.proto-opts a{padding:3px 10px;border-radius:99px;color:rgba(255,255,255,.85);text-decoration:none}
.proto-opts a:hover{background:rgba(255,255,255,.1)}
.proto-opts a[aria-current]{background:rgba(255,255,255,.18);color:#fff;font-weight:700}

/* hero on the colour: above the form on phones and tablets, beside it on wide screens */
.page{max-width:calc(800px + 2 * var(--gutter));margin:0 auto}
.hero{padding:6px var(--gutter) 24px;color:#fff}
.hero-eyebrow{display:inline-flex;align-items:center;gap:9px;height:32px;padding:0 14px 0 12px;border-radius:99px;background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.22);-webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px);font-size:13px;font-weight:600;color:rgba(255,255,255,.94)}
.hero-eyebrow .dot{width:7px;height:7px;border-radius:50%;background:#A3CEEB;box-shadow:0 0 0 4px rgba(163,206,235,.22)}
.hero-title{margin-top:16px;font-size:36px;line-height:1.06;font-weight:800;letter-spacing:-.035em}
.hero-title em{font-style:normal;color:#A3CEEB}
.hero-intro{margin-top:12px;max-width:36ch;font-size:15.5px;line-height:1.6;color:rgba(255,255,255,.82)}
.hero-note{display:none}
.hero-note-ico{flex:none;display:grid;place-items:center;width:40px;height:40px;border-radius:12px;border:1px solid rgba(255,255,255,.24);background:rgba(255,255,255,.08);color:#A3CEEB}
.hero-note-ico .i{width:20px;height:20px}
.hero-note b{display:block;font-size:14px;font-weight:700}
.hero-note p{margin-top:3px;font-size:13px;line-height:1.6;color:rgba(255,255,255,.74)}
@media (max-width:359px){.hero-title{font-size:32px}}
@media (min-width:768px){
  .hero{padding:14px var(--gutter) 30px}
  .hero-title{font-size:46px}
  .hero-intro{font-size:17px}
  .hero-note{display:flex;gap:14px;align-items:flex-start;max-width:520px;margin-top:26px;padding-top:22px;border-top:1px solid rgba(255,255,255,.18)}
}
@media (min-width:1180px){
  .nav-in,.foot{max-width:1260px}
  .page{display:grid;grid-template-columns:340px minmax(0,1fr);column-gap:56px;align-items:start;max-width:1260px;padding:0 var(--gutter)}
  .hero{position:sticky;top:28px;padding:52px 0 0}
  .page .tracker,.page .layout{max-width:none;padding-left:0;padding-right:0}
}
@media (min-width:1360px){.page{grid-template-columns:400px minmax(0,1fr);column-gap:72px}.hero-title{font-size:52px}}

/* card header: service tag and step count */
.step-meta{display:flex;align-items:center;justify-content:space-between;gap:12px;width:100%;font-size:13px;font-weight:700;letter-spacing:.01em}
.step-meta .tag{color:var(--ink-3);font-weight:600}
.step-meta .count{background:var(--grad);-webkit-background-clip:text;background-clip:text;color:transparent}

/* soft notes with an icon */
.soft-note{display:flex;gap:12px;align-items:flex-start;margin-top:26px;padding:15px 16px;border-radius:16px;background:var(--tint);font-size:13.5px;line-height:1.55;color:var(--ink-2)}
.soft-note .i{flex:none;width:18px;height:18px;margin-top:1px;color:var(--navy)}
fieldset.field>.hint{margin-top:8px}
.check a{color:var(--navy);font-weight:700;text-underline-offset:3px}
.checks-stack+.soft-note{margin-top:18px}

/* one message for the step */
.notice{display:flex;gap:10px;align-items:flex-start;margin-top:28px;padding:14px 16px;border-radius:16px;background:var(--error-bg);border:1.5px solid #F4C7CB;color:var(--error);font-size:14px;font-weight:600;line-height:1.45}
.notice .i{width:18px;height:18px;margin-top:1px;stroke-width:2.2}

/* save a draft on this device */
.draftbar{display:flex;flex-wrap:wrap;align-items:center;gap:2px 16px;margin-top:26px;font-size:13.5px;line-height:1.4;color:var(--ink-3)}
.draft-check{display:inline-flex;align-items:center;gap:10px;min-height:44px;cursor:pointer;color:var(--ink-2);font-weight:600}
.draft-check input{-webkit-appearance:none;appearance:none;flex:none;width:20px;height:20px;margin:0;border:1.5px solid var(--ink-4);border-radius:6px;background:#fff;cursor:pointer;transition:all .25s var(--spring)}
.draft-check input:checked{border-color:transparent;background:var(--ok) center/12px no-repeat,linear-gradient(135deg,var(--navy),var(--blue))}
.draft-status:empty{display:none}
.draft-del{min-height:44px;margin-left:auto;padding:0;border:0;background:none;color:var(--navy);font-size:13.5px;font-weight:700;text-decoration:underline;text-underline-offset:3px}
.draft-del:hover{color:var(--blue)}
@media (max-width:479px){.draft-del{margin-left:0}}
.draftbar+.actions{margin-top:20px}

/* phones: a compact support button, so the partner line under the title stays whole */
@media (max-width:479px){.nav-help{height:40px;padding:0 14px;gap:6px;font-size:13px}.nav-help .i{display:none}.nav-right{gap:0}}
@media (max-width:379px){.nav-help{width:40px;padding:0;gap:0;font-size:0}.nav-help .i{display:block}}
/* the confetti stays inside the card, so the page never scrolls sideways (clip keeps the sticky action bar working) */
.content{overflow:clip}

/* footer */
.foot-q{font-size:13px;color:rgba(255,255,255,.88)}
.foot-note{max-width:64ch}
.foot a{color:#fff;font-weight:600;text-underline-offset:3px}

/* finish */
.done .btn-primary{margin-top:6px}

/* step tracker: one pill bar with three segments, every step named at every width
   (client, 17 Dec: the phone bar showed lone ticks in empty space). Overrides v4's 5-6 step rules. */
.tracker .stepper{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:4px;overflow:visible}
.tracker .stepper .st{flex:none;min-width:0}
.tracker .stepper .st .st-title{display:inline}
.tracker .stepper .st .st-btn{justify-content:center;gap:9px;padding:0 12px}
.tracker .stepper .st.is-done .st-btn{color:#fff}
@media (max-width:1023px){
  .tracker .stepper .st .st-btn{height:40px;gap:7px;padding:0 8px;font-size:13px}
  .tracker .stepper .st-num{width:24px;height:24px;font-size:11.5px}
  .tracker .stepper .st-num .i{width:12px;height:12px}
}
/* phones: segments sized to their names, the spare space shared out evenly */
@media (max-width:479px){.tracker .stepper{grid-template-columns:repeat(3,auto);justify-content:stretch}}
@media (max-width:379px){
  .tracker .stepper{gap:2px;padding:4px}
  .tracker .stepper .st .st-btn{gap:5px;padding:0 6px;font-size:12px}
  .tracker .stepper .st-num{width:20px;height:20px;font-size:10.5px}
  .tracker .stepper .st-num .i{width:11px;height:11px}
}
"""


def build_blue(blue_href, apple_href, assets):
    css = style_of(ROOT / "v4" / "index.html") + BLUE_CSS_ADD
    done_mark = ('<div class="confetti" aria-hidden="true"></div>\n          <svg class="done-mark" viewBox="0 0 96 96" aria-hidden="true"><defs><linearGradient id="doneGrad" x1="0" y1="0" x2="1" y2="1">'
                 '<stop offset="0" stop-color="#1362A6"/><stop offset=".55" stop-color="#237FC2"/><stop offset="1" stop-color="#479DD6"/></linearGradient></defs>'
                 '<circle cx="48" cy="48" r="46"/><path d="M30 49.5 42.5 62 66 36"/></svg>')
    steps = (STEPS.replace("{{DONE_MARK}}", done_mark)
             .replace("{{BACK_ICON}}", '<svg class="i i-back" aria-hidden="true"><use href="#i-back"/></svg>')
             .replace("{{NEXT_ICON}}", '<svg class="i i-next" aria-hidden="true"><use href="#i-next"/></svg>'))
    return f"""<!doctype html>
<html lang="en" data-design="blue">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Your Canada journey starts here · Pre-arrival application</title>
<meta name="description" content="A simple, customer-first experience for starting your Canadian banking journey with Aether Connect and BMO.">
<meta name="theme-color" content="#0A2C4E">
<link rel="icon" type="image/svg+xml" href="{assets}aether-connect-symbol.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400..800&display=swap" rel="stylesheet">
{HEAD_COMMENT}
<style>
{css}</style>
</head>
<body>
<a class="skip" href="#main">Skip to the form</a>

{proto("blue", blue_href, apple_href)}

{SPRITE}

<div class="bg" aria-hidden="true"><i class="b1"></i><i class="b2"></i><i class="b3"></i></div>

<header class="nav">
  <div class="nav-in">
    <a class="brand brand-logos" href="https://aetherconnect.ai/" aria-label="Aether Connect home">
      <img class="logo-ac" src="{assets}aether-connect-logo-white.svg" alt="Aether Connect" width="98" height="38">
      <span class="brand-sep" aria-hidden="true"></span>
      <img class="logo-bmo" src="{assets}bmo-logo-white.svg" alt="BMO" width="87" height="31">
    </a>
    <div class="nav-right">
      <span class="nav-q">Questions? We're here to help.</span>
      <a class="nav-help" href="mailto:care@aetherconnect.ai" aria-label="Get support"><svg class="i" aria-hidden="true"><use href="#i-out"/></svg>Get support</a>
    </div>
  </div>
</header>

<div class="page">
  <section class="hero" aria-labelledby="hero-title">
{HERO_TEXT}
    <div class="hero-note">
      <span class="hero-note-ico" aria-hidden="true"><svg class="i"><use href="#i-shield"/></svg></span>
      <div><b>{NOTE_B}</b><p>{NOTE_P}</p></div>
    </div>
  </section>

  <div class="work">
    <nav class="tracker" aria-label="Application steps" data-scroll-anchor><ol class="stepper" data-stepper></ol></nav>
    <div class="layout">
    <main class="content" id="main">
      <p class="sr-only" aria-live="polite" data-announce></p>
{steps}
    </main>
    </div>
  </div>
</div>

{FOOT}

<script>
{JS}</script>
</body>
</html>
"""


# ═══════════════════════════════ APPLE ═══════════════════════════════
APPLE_CSS_ADD = """
/* ═════ v5 additions: V5 content in the Apple-style design ═════ */
.nav-right{display:flex;align-items:center;gap:18px;flex:none}
.nav-q{font-size:14px;color:var(--ink-3)}
@media (max-width:767px){.nav-q{display:none}}
a.nav-link{text-decoration:none}
/* Aether Connect | BMO in colour on the white bar */
.brand-logos{gap:12px;text-decoration:none}
.brand.brand-logos img{display:block;width:auto;flex:none}
.brand.brand-logos .logo-ac{height:30px}
.brand.brand-logos .logo-bmo{height:24px}
.brand-sep{flex:none;width:1px;height:24px;background:var(--line)}
@media (max-width:479px){.brand-logos{gap:10px}.brand.brand-logos .logo-ac{height:28px}.brand.brand-logos .logo-bmo{height:22px}}
.proto-opts{display:inline-flex;align-items:center;gap:4px}
.proto-opts a{padding:2px 10px;border-radius:99px;color:var(--action);text-decoration:none}
.proto-opts a:hover{background:#fff}
.proto-opts a[aria-current]{background:#fff;color:var(--ink);font-weight:600;box-shadow:0 0 0 1px var(--line)}

/* hero: a big, quiet headline above the form */
.hero{max-width:calc(640px + 2 * var(--gutter));margin:0 auto;padding:32px var(--gutter) 4px}
@media (min-width:1100px){.hero{max-width:1088px;padding-top:56px}}
.hero-eyebrow{font-size:15px;font-weight:600;line-height:1.3;color:var(--action);margin-bottom:10px}
.hero-eyebrow .dot{display:none}
.hero-title{font-family:var(--display);font-size:40px;line-height:1.06;font-weight:700;letter-spacing:-.032em}
.hero-title em{font-style:normal;color:var(--action)}
@media (max-width:359px){.hero-title{font-size:34px}}
@media (min-width:768px){.hero-title{font-size:56px;line-height:1.04}}
@media (min-width:1100px){.hero-title{font-size:64px}}
.hero-intro{margin-top:14px;max-width:40ch;font-size:19px;line-height:1.42;color:var(--ink-3)}
@media (min-width:768px){.hero-intro{font-size:21px;line-height:1.38}}
.hero-note{display:none}
@media (min-width:768px) and (max-width:1099px){
  .hero-note{display:block;margin-top:24px;padding:16px 18px;border-radius:var(--r);background:var(--fill);font-size:14px;line-height:1.43;color:var(--ink-3)}
  .hero-note b{display:block;margin-bottom:2px;font-size:15px;font-weight:600;color:var(--ink)}
}
@media (min-width:1100px){.content{padding-top:40px}.side{margin-top:40px}}
.side-note{display:grid;gap:4px;padding-top:20px;border-top:1px solid var(--line);font-size:14px;line-height:1.43;color:var(--ink-3)}
.side-note b{font-size:15px;font-weight:600;color:var(--ink)}

/* step header: service tag (and the step count on wide screens; phones show it above) */
.step-meta{display:flex;justify-content:space-between;gap:12px;font-size:14px;line-height:1.3;color:var(--ink-3)}
@media (max-width:1099px){.step-meta .count{display:none}}

/* soft notes with an icon */
.soft-note{display:flex;gap:12px;align-items:flex-start;margin-top:28px;padding:14px 16px;border-radius:var(--r);background:var(--fill);font-size:14px;line-height:1.43;color:var(--ink-2)}
.soft-note .i{flex:none;width:18px;height:18px;margin-top:1px;color:var(--ink-3)}
fieldset.field>.hint{margin-top:8px}
.check a{color:var(--action)}
.checks-stack+.soft-note{margin-top:20px}

/* one message for the step */
.notice{display:flex;gap:10px;align-items:flex-start;margin-top:32px;padding:14px 16px;border-radius:var(--r);background:var(--error-bg);color:var(--error);font-size:15px;line-height:1.43}
.notice .i{width:18px;height:18px;margin-top:1px;stroke-width:2}

/* save a draft on this device */
.draftbar{display:flex;flex-wrap:wrap;align-items:center;gap:2px 16px;margin-top:28px;font-size:14px;line-height:1.4;color:var(--ink-3)}
.draft-check{display:inline-flex;align-items:center;gap:10px;min-height:44px;cursor:pointer;color:var(--ink)}
.draft-check input{-webkit-appearance:none;appearance:none;flex:none;width:20px;height:20px;margin:0;border:1px solid var(--ink-4);border-radius:6px;background:#fff;cursor:pointer}
.draft-check input:checked{border-color:var(--action);background:var(--action) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='white' stroke-width='3' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M20 6 9 17l-5-5'/%3E%3C/svg%3E") center/13px no-repeat}
.draft-status:empty{display:none}
.draft-del{min-height:44px;margin-left:auto;padding:0;border:0;background:none;color:var(--action);font-size:14px}
.draft-del:hover{text-decoration:underline;text-underline-offset:3px}
@media (max-width:479px){.draft-del{margin-left:0}}
.draftbar+.actions{margin-top:24px}

/* footer, centred */
.foot-in{flex-direction:column;align-items:center;justify-content:center;gap:8px;text-align:center}
.foot-q{font-size:13px;color:var(--ink-2)}
.foot-note{max-width:64ch}
.foot a{color:var(--action);text-decoration:none}
.foot a:hover{text-decoration:underline;text-underline-offset:3px}

/* finish */
html[data-at="done"] .mprog{display:none}
.done-ok{display:grid;place-items:center;width:64px;height:64px;border-radius:50%;background:var(--action);color:#fff}
.done-ok .i{width:30px;height:30px;stroke-width:2.6}
.done .note{max-width:520px}
"""


def build_apple(blue_href, apple_href, assets):
    css = style_of(ROOT / "v2" / "index.html") + APPLE_CSS_ADD
    steps = (STEPS.replace("{{DONE_MARK}}", '<span class="done-ok" aria-hidden="true"><svg class="i"><use href="#i-check"/></svg></span>')
             .replace("{{BACK_ICON}}", "").replace("{{NEXT_ICON}}", ""))
    return f"""<!doctype html>
<html lang="en" data-design="apple">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Your Canada journey starts here · Pre-arrival application</title>
<meta name="description" content="A simple, customer-first experience for starting your Canadian banking journey with Aether Connect and BMO.">
<meta name="theme-color" content="#FFFFFF">
<link rel="icon" type="image/svg+xml" href="{assets}aether-connect-symbol.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:opsz,wght@14..32,400..700&display=swap" rel="stylesheet">
{HEAD_COMMENT}
<style>
{css}</style>
</head>
<body>
<a class="skip" href="#main">Skip to the form</a>

{proto("apple", blue_href, apple_href)}

{SPRITE}

<header class="nav">
  <div class="nav-in">
    <a class="brand brand-logos" href="https://aetherconnect.ai/" aria-label="Aether Connect home">
      <img class="logo-ac" src="{assets}aether-connect-logo.svg" alt="Aether Connect" width="78" height="30">
      <span class="brand-sep" aria-hidden="true"></span>
      <img class="logo-bmo" src="{assets}bmo-logo.svg" alt="BMO" width="67" height="24">
    </a>
    <div class="nav-right">
      <span class="nav-q">Questions? We're here to help.</span>
      <a class="nav-link" href="mailto:care@aetherconnect.ai">Get support</a>
    </div>
  </div>
  <div class="nav-progress" aria-hidden="true"><i data-pct-bar></i></div>
</header>

<section class="hero" aria-labelledby="hero-title">
{HERO_TEXT}
  <div class="hero-note"><b>{NOTE_B}</b>{NOTE_P}</div>
</section>

<!-- phone and tablet: the step count, and every step on tap -->
<div class="mprog" data-scroll-anchor>
  <button type="button" class="mprog-toggle" aria-expanded="false" aria-controls="mprog-list" data-mprog-toggle>
    <span data-mprog-count>Step 1 of 3</span>
    <span class="mprog-more">All steps <svg class="i" aria-hidden="true"><use href="#i-down"/></svg></span>
  </button>
  <div class="mprog-list" id="mprog-list" hidden><ol class="stepper" data-stepper aria-label="Steps"></ol></div>
</div>

<div class="layout">
    <main class="content" id="main" data-scroll-anchor>
      <p class="sr-only" aria-live="polite" data-announce></p>
{steps}
    </main>

    <!-- desktop: the steps and the guidance note beside the form -->
    <aside class="side" aria-label="Your application">
      <h2 class="side-title">Your application</h2>
      <ol class="stepper" data-stepper aria-label="Steps"></ol>
      <div class="side-note"><b>{NOTE_B}</b><p>{NOTE_P}</p></div>
    </aside>
</div>

{FOOT}

<script>
{JS}</script>
</body>
</html>
"""


def write(rel, html, asset_src=True):
    out = ROOT / rel
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    if asset_src:
        dst = out.parent / "assets"
        if dst.exists():
            shutil.rmtree(dst)
        shutil.copytree(ROOT / "assets", dst)
    print("wrote", rel, len(html))


write("v5/blue/index.html", build_blue("./", "../apple/", "assets/"))
write("v5/apple/index.html", build_apple("../blue/", "./", "assets/"))
write("v5/index.html", '<!doctype html><meta charset="utf-8"><title>v5</title><meta http-equiv="refresh" content="0; url=blue/"><a href="blue/">Option 1 · Blue</a> · <a href="apple/">Option 2 · Apple style</a>\n', asset_src=False)
# The root link shows the partner form (v4), a different form; v5 lives under /v5/ only.
shutil.copy(ROOT / "v4" / "index.html", ROOT / "index.html")
print("root index.html = v4 (partner form)")


# ═══════════════ aether-lead-magnet site (client, 17 Dec 2026) ═══════════════
#   /           the partner form (5 steps), blue, with Aether Connect | BMO logos added to the top bar
#   /apple/     the same form, Apple style (v2), logos added
#   /v2/        the V5 request (3 steps), blue          /v2/apple/  the V5 request, Apple style
# The partner pages are v4 / v2 with ONLY the logos and the option switch added (client: "nothing else").
SITE = ROOT / "sites" / "aether-lead-magnet"

PARTNER_BLUE_CSS = """
/* ── Aether Connect | BMO logos in the top bar (client, 17 Dec 2026) ── */
.cobrand{display:flex;align-items:center;gap:12px;flex:none;margin-left:auto}
.cobrand img{display:block;width:auto;flex:none}
.cobrand .logo-ac{height:32px}
.cobrand .logo-bmo{height:26px}
.cobrand-sep{flex:none;width:1px;height:24px;background:rgba(255,255,255,.32)}
.nav-help{margin-left:8px}
@media (max-width:767px){.cobrand .logo-ac{height:28px}.cobrand .logo-bmo{height:23px}.cobrand-sep{height:22px}}
@media (max-width:639px){
  .nav-in{flex-wrap:wrap;row-gap:14px}
  .nav-help{margin-left:0}
  .cobrand{order:3;width:100%;margin-left:0;padding-top:14px;border-top:1px solid rgba(255,255,255,.16)}
}
.proto-opts{display:inline-flex;align-items:center;gap:4px}
.proto-opts a{padding:3px 10px;border-radius:99px;color:rgba(255,255,255,.85);text-decoration:none}
.proto-opts a:hover{background:rgba(255,255,255,.1)}
.proto-opts a[aria-current]{background:rgba(255,255,255,.18);color:#fff;font-weight:700}
"""

PARTNER_APPLE_CSS = """
/* ── Aether Connect | BMO logos in the top bar (client, 17 Dec 2026) ── */
.cobrand{display:flex;align-items:center;gap:11px;flex:none;margin-left:auto;margin-right:18px}
.cobrand img{display:block;width:auto;flex:none}
.cobrand .logo-ac{height:26px}
.cobrand .logo-bmo{height:21px}
.cobrand-sep{flex:none;width:1px;height:20px;background:var(--line)}
.cobrand-m{display:none}
@media (max-width:639px){
  .nav .cobrand{display:none}
  .cobrand-m{display:block;border-bottom:1px solid var(--hair)}
  .cobrand-m .cobrand{max-width:1088px;margin:0 auto;padding:10px var(--gutter)}
}
.proto-opts{display:inline-flex;align-items:center;gap:4px}
.proto-opts a{padding:2px 10px;border-radius:99px;color:var(--action);text-decoration:none}
.proto-opts a:hover{background:#fff}
.proto-opts a[aria-current]{background:#fff;color:var(--ink);font-weight:600;box-shadow:0 0 0 1px var(--line)}
"""


def cobrand(assets, white):
    sfx = "-white" if white else ""
    return (f'<div class="cobrand" role="group" aria-label="Aether Connect and BMO">'
            f'<img class="logo-ac" src="{assets}aether-connect-logo{sfx}.svg" alt="Aether Connect" width="83" height="32">'
            f'<span class="cobrand-sep" aria-hidden="true"></span>'
            f'<img class="logo-bmo" src="{assets}bmo-logo{sfx}.svg" alt="BMO" width="73" height="26"></div>')


def partner(src, design, blue_href, apple_href, assets):
    s = (ROOT / src / "index.html").read_text(encoding="utf-8")
    def sub(old, new):
        nonlocal s
        assert s.count(old) == 1, (src, old)
        s = s.replace(old, new)
    sub("</style>", (PARTNER_BLUE_CSS if design == "blue" else PARTNER_APPLE_CSS) + "</style>")
    b = ' aria-current="page"' if design == "blue" else ""
    a = ' aria-current="page"' if design == "apple" else ""
    sub("<span><b>Design prototype</b> · nothing is sent</span>",
        f'<span><b>Design prototype</b> · nothing is sent</span>\n  <span class="proto-opts">Option: <a href="{blue_href}"{b}>1 · Blue</a><a href="{apple_href}"{a}>2 · Apple style</a></span>')
    if design == "blue":
        sub('    <button type="button" class="nav-help" data-open-help>',
            f'    {cobrand(assets, True)}\n    <button type="button" class="nav-help" data-open-help>')
    else:
        sub('    <button type="button" class="nav-link" data-open-help>Help</button>',
            f'    {cobrand(assets, False)}\n    <button type="button" class="nav-link" data-open-help>Help</button>')
        bar = '  <div class="nav-progress" aria-hidden="true"><i data-pct-bar></i></div>\n</header>'
        sub(bar, f'{bar}\n<div class="cobrand-m">{cobrand(assets, False)}</div>')
    s = s.replace('src="assets/', f'src="{assets}').replace('href="assets/', f'href="{assets}')
    return s


def site_write(rel, html):
    out = SITE / rel
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print("wrote sites/aether-lead-magnet/" + rel, len(html))


if SITE.exists():
    for p in SITE.iterdir():
        if p.name != ".vercel":
            shutil.rmtree(p) if p.is_dir() else p.unlink()
SITE.mkdir(parents=True, exist_ok=True)
shutil.copytree(ROOT / "assets", SITE / "assets")
site_write("index.html", partner("v4", "blue", "./", "apple/", "assets/"))
site_write("apple/index.html", partner("v2", "apple", "../", "./", "../assets/"))
site_write("v2/index.html", build_blue("./", "apple/", "../assets/"))
site_write("v2/apple/index.html", build_apple("../", "./", "../../assets/"))
# /v2 → /v2/ so the relative links and assets resolve
(SITE / "vercel.json").write_text('{\n  "trailingSlash": true\n}\n', encoding="utf-8")
print("wrote sites/aether-lead-magnet/vercel.json")
