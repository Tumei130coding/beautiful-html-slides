# -*- coding: utf-8 -*-
import os

ROOT = "/Users/chenli/Documents/vibe coding/beautiful html slides"
SRC = os.path.join(ROOT, "beautiful-html-templates", "templates", "capsule", "template.html")
OUT = os.path.join(ROOT, "deck", "present-perfect-grammar.html")

src = open(SRC, encoding="utf-8").read()
head = src.split("<body>", 1)[0]
script = src.split("<script>", 1)[1].rsplit("</script>", 1)[0]

# ---- Head injection: CJK fonts + per-glyph fallback + two custom in-system layouts ----
INJECT = '''<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@400;500;700;900&family=Noto+Serif+SC:wght@500;700;900&display=swap" rel="stylesheet">
<style id="bilingual-extend">
  /* Keep the template's display/body fonts for Latin; add a Chinese face as a
     per-glyph fallback so CJK renders properly everywhere. */
  :root{
    --font-display:'Bodoni Moda','Noto Serif SC',serif;
    --font-body:'Space Grotesk','Noto Sans SC',sans-serif;
  }

  /* ===== Custom layout A — textbook example rows (same pill/outline/shadow system) ===== */
  .slide-ex{justify-content:center;background:
      radial-gradient(ellipse at 0% 0%, rgba(160,108,232,0.08) 0%, transparent 45%),
      radial-gradient(ellipse at 100% 100%, rgba(200,217,78,0.10) 0%, transparent 45%),
      var(--bg);}
  .slide-ex .slide-inner{max-width:1000px;width:100%;margin:0 auto;display:flex;flex-direction:column;gap:2rem;}
  .slide-ex .slide-header{text-align:center;}
  .slide-ex .slide-header .header-pill{display:inline-block;background:var(--lavender);padding:0.4rem 1.2rem;border-radius:9999px;border:2px solid var(--outline);font-size:0.7rem;font-weight:600;text-transform:uppercase;letter-spacing:0.1em;margin-bottom:1rem;}
  .slide-ex .slide-header h2{font-family:var(--font-display);font-size:clamp(1.8rem,3.5vw,3rem);font-weight:700;letter-spacing:-0.01em;}
  .slide-ex .ex-list{display:flex;flex-direction:column;gap:1.25rem;}
  .slide-ex .ex-card{background:#fff;border:2px solid var(--outline);border-radius:1.5rem;padding:1.4rem 2rem;box-shadow:6px 6px 0 var(--shadow);display:flex;align-items:center;gap:1.5rem;}
  .slide-ex .ex-num{flex-shrink:0;width:48px;height:48px;border-radius:50%;border:2px solid var(--outline);display:flex;align-items:center;justify-content:center;font-family:var(--font-display);font-weight:700;font-size:1.2rem;background:var(--peach);}
  .slide-ex .ex-body{display:flex;flex-direction:column;gap:0.35rem;}
  .slide-ex .ex-en{font-family:var(--font-display);font-size:clamp(1.05rem,1.8vw,1.45rem);font-weight:600;line-height:1.3;}
  .slide-ex .ex-cn{font-size:0.95rem;opacity:0.65;line-height:1.45;}
  .slide-ex .ex-hl{display:inline-block;background:var(--lime);padding:0.02rem 0.55rem;border-radius:9999px;border:2px solid var(--outline);font-weight:700;}

  /* ===== Custom layout B — two-column comparison (same card vocabulary) ===== */
  .slide-cmp{justify-content:center;background:
      radial-gradient(ellipse at 50% 0%, rgba(232,93,78,0.06) 0%, transparent 40%),
      var(--bg);}
  .slide-cmp .slide-inner{max-width:1050px;width:100%;margin:0 auto;display:flex;flex-direction:column;gap:2rem;}
  .slide-cmp .slide-header{text-align:center;}
  .slide-cmp .slide-header h2{font-family:var(--font-display);font-size:clamp(1.7rem,3.3vw,2.8rem);font-weight:700;letter-spacing:-0.01em;}
  .slide-cmp .cmp-grid{display:grid;grid-template-columns:1fr 1fr;gap:2rem;}
  .slide-cmp .cmp-col{background:#fff;border:2px solid var(--outline);border-radius:2rem;padding:2rem;box-shadow:8px 8px 0 var(--shadow);display:flex;flex-direction:column;gap:1rem;}
  .slide-cmp .cmp-head{display:flex;align-items:center;gap:0.75rem;flex-wrap:wrap;}
  .slide-cmp .cmp-tag{display:inline-block;padding:0.35rem 1.1rem;border-radius:9999px;border:2px solid var(--outline);font-size:0.78rem;font-weight:700;letter-spacing:0.04em;}
  .slide-cmp .cmp-col h3{font-family:var(--font-display);font-size:1.35rem;font-weight:700;}
  .slide-cmp .cmp-row{display:flex;flex-direction:column;gap:0.15rem;border-top:2px dashed rgba(30,30,30,0.15);padding-top:0.85rem;}
  .slide-cmp .cmp-k{font-size:0.68rem;font-weight:700;text-transform:uppercase;letter-spacing:0.08em;opacity:0.5;}
  .slide-cmp .cmp-en{font-family:var(--font-display);font-size:1.05rem;font-weight:600;line-height:1.3;}
  .slide-cmp .cmp-cn{font-size:0.85rem;opacity:0.65;line-height:1.4;}
  .slide-cmp .cmp-hl{display:inline-block;background:var(--yellow);padding:0.02rem 0.5rem;border-radius:9999px;border:2px solid var(--outline);font-weight:700;}

  /* ===== Enlarge small text for readability ===== */
  .slide-2 .left-content p,
  .slide-9 .text-side p{font-size:clamp(1.05rem,1.35vw,1.28rem);line-height:1.65;}
  .slide-3 .pillar-card p{font-size:1.05rem;line-height:1.6;}
  .slide-3 .pillar-card h3{font-size:1.55rem;}
  .slide-6 .timeline-step .step-label{font-size:1rem;}
  .slide-6 .timeline-step .step-desc{font-size:0.95rem;}
  .slide-7 .stat-pill .stat-label{font-size:0.95rem;}
  .slide-3 .slide-header .header-pill,
  .slide-ex .slide-header .header-pill{font-size:0.84rem;}
  .slide-5 .statement-box .attribution{font-size:1rem;}
  .slide-10 .closing-pill{font-size:0.92rem;}
  .slide-10 .closing-sub{font-size:0.98rem;}
  .slide-9 .text-side .text-pills .mini-pill{font-size:1.02rem;font-weight:600;}
  .slide-1 .main-title .subtitle{font-size:clamp(0.95rem,1.7vw,1.25rem);}
  .slide-1 .title-pill{font-size:0.95rem;}
  .slide-ex .ex-en{font-size:clamp(1.45rem,2.25vw,1.95rem);}
  .slide-ex .ex-cn{font-size:1.05rem;}
  .slide-cmp .cmp-tag{font-size:0.88rem;}
  .slide-cmp .cmp-col h3{font-size:1.45rem;}
  .slide-cmp .cmp-k{font-size:0.8rem;}
  .slide-cmp .cmp-en{font-size:1.24rem;}
  .slide-cmp .cmp-cn{font-size:0.96rem;}

  /* ===== Enlarge English example sentences & vocabulary specifically ===== */
  .slide-3 .pillar-card p strong{font-size:1.12em;}
  .slide-8 .diagram-node{font-size:0.95rem;}
</style>
'''
head = head.replace("</head>", INJECT + "</head>", 1)

# ---- Slides (lesson order via data-slide; visual layout via the .slide-N class) ----
SLIDES = r'''
  <!-- 1 — Cover -->
  <div class="slide slide-1 active" data-slide="1">
    <div class="deco-pills">
      <div class="deco-pill pill-coral"   style="width:130px;height:55px;top:12%;left:8%;transform:rotate(-12deg);font-size:0.85rem;">时态</div>
      <div class="deco-pill pill-lavender" style="width:150px;height:58px;top:18%;right:12%;transform:rotate(8deg);font-size:0.82rem;">have / has</div>
      <div class="deco-pill pill-sky"      style="width:120px;height:50px;top:72%;left:15%;transform:rotate(6deg);font-size:0.8rem;">过去分词</div>
      <div class="deco-pill pill-lime"     style="width:130px;height:52px;top:78%;right:18%;transform:rotate(-8deg);font-size:0.8rem;">already</div>
      <div class="deco-pill pill-peach"    style="width:90px;height:90px;border-radius:50%;top:15%;left:46%;font-size:0.72rem;">2026</div>
      <div class="deco-pill pill-white"    style="width:110px;height:48px;top:65%;right:8%;transform:rotate(15deg);font-size:0.75rem;opacity:0.7;">since</div>
      <div class="deco-pill pill-violet"   style="width:92px;height:92px;border-radius:50%;top:73%;left:4%;font-size:0.72rem;">yet</div>
    </div>
    <div class="title-pill">第一课</div>
    <h1 class="main-title">
      现在完成时
      <span class="subtitle">The Present Perfect · 一起学英语语法 · 2026年6月</span>
    </h1>
  </div>

  <!-- 2 — Why it matters (intro split layout) -->
  <div class="slide slide-2" data-slide="2">
    <div class="slide-inner">
      <div class="left-content">
        <div class="accent-line"></div>
        <h2>它到底在说什么？</h2>
        <p>现在完成时把<strong>过去发生的事</strong>和<strong>现在</strong>连在一起。它关心的不是“什么时候发生”，而是“现在怎么样”。</p>
        <p>我们在意的是<strong>现在还能感受到的结果</strong>，而不是它具体发生在哪一刻。</p>
      </div>
      <div class="right-visual">
        <div class="orbit-center" style="font-size:1.5rem;text-align:center;line-height:1.15;">过去<br>↕<br>现在</div>
        <div class="orbit-pill pill-coral"    style="width:90px;height:42px;top:10%;left:20%;transform:rotate(-20deg);">have</div>
        <div class="orbit-pill pill-lime"     style="width:90px;height:42px;top:5%;right:15%;transform:rotate(15deg);">has</div>
        <div class="orbit-pill pill-sky"      style="width:110px;height:44px;bottom:15%;left:8%;transform:rotate(10deg);">+ 过去分词</div>
        <div class="orbit-pill pill-lavender" style="width:95px;height:44px;bottom:10%;right:10%;transform:rotate(-12deg);">already</div>
        <div class="orbit-pill pill-yellow"   style="width:82px;height:38px;top:42%;left:-2%;transform:rotate(25deg);font-size:0.62rem;">since</div>
        <div class="orbit-pill pill-violet"   style="width:80px;height:38px;top:46%;right:-2%;transform:rotate(-18deg);font-size:0.62rem;">for</div>
      </div>
    </div>
  </div>

  <!-- 4 — Three key points (pillars layout) -->
  <div class="slide slide-3" data-slide="3">
    <div class="slide-inner">
      <div class="slide-header">
        <div class="header-pill">核心要点</div>
        <h2>三个关键点</h2>
      </div>
      <div class="cards-grid">
        <div class="pillar-card">
          <div class="card-icon pill-coral">一</div>
          <h3>结构</h3>
          <p><strong>have / has + 过去分词</strong><br>例：I <strong>have eaten</strong>. / She <strong>has gone</strong>.<br>第三人称单数用 has，其余用 have。</p>
        </div>
        <div class="pillar-card">
          <div class="card-icon pill-lime">二</div>
          <h3>用法</h3>
          <p>过去做过、对<strong>现在</strong>仍有影响的事；或从过去一直<strong>持续到现在</strong>的状态。</p>
        </div>
        <div class="pillar-card">
          <div class="card-icon pill-sky">三</div>
          <h3>标志词</h3>
          <p>看到 already、yet、ever、never、just、since、for 这些词，<br>常常就是现在完成时。</p>
        </div>
      </div>
    </div>
  </div>

  <!-- 5 — The form (diagram / flow layout) -->
  <div class="slide slide-8" data-slide="4">
    <div class="slide-inner">
      <div class="slide-header"><h2>句子怎么搭</h2></div>
      <div class="diagram-container">
        <div class="diagram-node pill-white" style="min-width:120px;">主语</div>
        <div class="diagram-connector"></div>
        <div class="diagram-node pill-lavender" style="min-width:150px;">have / has</div>
        <div class="diagram-connector"></div>
        <div class="diagram-node" style="background:var(--lime);min-width:150px;">过去分词</div>
        <div class="diagram-connector"></div>
        <div class="diagram-node pill-coral" style="min-width:130px;">完整句子</div>
      </div>
      <div style="display:flex;justify-content:center;gap:2rem;margin-top:2.5rem;flex-wrap:wrap;">
        <div style="text-align:center;max-width:210px;">
          <div class="pill pill-filled pill-sky" style="padding:0.5rem 1.2rem;font-size:0.86rem;margin-bottom:0.5rem;">肯定句</div>
          <div style="font-size:1.1rem;opacity:0.72;line-height:1.55;">She <strong>has finished</strong> her homework.<br>她已经写完作业了。</div>
        </div>
        <div style="text-align:center;max-width:210px;">
          <div class="pill pill-filled pill-violet" style="padding:0.5rem 1.2rem;font-size:0.86rem;margin-bottom:0.5rem;">否定句</div>
          <div style="font-size:1.1rem;opacity:0.72;line-height:1.55;">She <strong>hasn’t finished</strong> it yet.<br>她还没写完。</div>
        </div>
        <div style="text-align:center;max-width:210px;">
          <div class="pill pill-filled pill-yellow" style="padding:0.5rem 1.2rem;font-size:0.86rem;margin-bottom:0.5rem;">疑问句</div>
          <div style="font-size:1.1rem;opacity:0.72;line-height:1.55;"><strong>Has</strong> she <strong>finished</strong> yet?<br>她写完了吗？</div>
        </div>
      </div>
    </div>
  </div>

  <!-- 6 — Examples (custom in-system layout) -->
  <div class="slide slide-ex" data-slide="5">
    <div class="slide-inner">
      <div class="slide-header">
        <div class="header-pill">课本例句</div>
        <h2>真实例句</h2>
      </div>
      <div class="ex-list">
        <div class="ex-card">
          <div class="ex-num">1</div>
          <div class="ex-body">
            <div class="ex-en">I <span class="ex-hl">have lived</span> in Shanghai for ten years.</div>
            <div class="ex-cn">我在上海住了十年了。（到现在还住在这里 → 强调持续）</div>
          </div>
        </div>
        <div class="ex-card">
          <div class="ex-num">2</div>
          <div class="ex-body">
            <div class="ex-en">She <span class="ex-hl">has just finished</span> her lunch.</div>
            <div class="ex-cn">她刚吃完午饭。（结果：现在不饿了 → 强调影响）</div>
          </div>
        </div>
        <div class="ex-card">
          <div class="ex-num">3</div>
          <div class="ex-body">
            <div class="ex-en"><span class="ex-hl">Have</span> you ever <span class="ex-hl">been</span> to London?</div>
            <div class="ex-cn">你去过伦敦吗？（询问人生经历 → 强调经验）</div>
          </div>
        </div>
      </div>
    </div>
  </div>

  <!-- 7 — Comparison (custom in-system layout) -->
  <div class="slide slide-cmp" data-slide="6">
    <div class="slide-inner">
      <div class="slide-header"><h2>对比一下：现在完成时 与 一般过去时</h2></div>
      <div class="cmp-grid">
        <div class="cmp-col">
          <div class="cmp-head"><span class="cmp-tag" style="background:var(--lime);">现在完成时</span><h3>Present Perfect</h3></div>
          <div class="cmp-row"><div class="cmp-k">何时用</div><div class="cmp-en">过去的事 + 现在的结果</div><div class="cmp-cn">不说具体时间</div></div>
          <div class="cmp-row"><div class="cmp-k">例句</div><div class="cmp-en">I <span class="cmp-hl">have lost</span> my key.</div><div class="cmp-cn">我钥匙丢了（现在还没找到）。</div></div>
          <div class="cmp-row"><div class="cmp-k">时间词</div><div class="cmp-en">already · yet · ever · since</div><div class="cmp-cn">看现在的情况</div></div>
        </div>
        <div class="cmp-col">
          <div class="cmp-head"><span class="cmp-tag" style="background:var(--sky);">一般过去时</span><h3>Past Simple</h3></div>
          <div class="cmp-row"><div class="cmp-k">何时用</div><div class="cmp-en">过去某个明确的时刻</div><div class="cmp-cn">和现在无关</div></div>
          <div class="cmp-row"><div class="cmp-k">例句</div><div class="cmp-en">I <span class="cmp-hl">lost</span> my key yesterday.</div><div class="cmp-cn">我昨天把钥匙丢了。</div></div>
          <div class="cmp-row"><div class="cmp-k">时间词</div><div class="cmp-en">yesterday · last week · in 2020</div><div class="cmp-cn">点明过去时间</div></div>
        </div>
      </div>
    </div>
  </div>

  <!-- 8 — Signal words (stats layout) -->
  <div class="slide slide-7" data-slide="7">
    <div class="slide-inner">
      <div class="slide-header"><h2>标志词</h2></div>
      <div class="stats-grid">
        <div class="stat-pill"><div class="stat-number" style="color:var(--coral);font-size:clamp(1.75rem,3vw,2.6rem);">already</div><div class="stat-label">已经<br>多用于肯定句</div><div class="stat-bar pill-coral"></div></div>
        <div class="stat-pill"><div class="stat-number" style="color:var(--lime);font-size:clamp(1.75rem,3vw,2.6rem);">yet</div><div class="stat-label">还（没）<br>用于否定 / 疑问</div><div class="stat-bar pill-lime"></div></div>
        <div class="stat-pill"><div class="stat-number" style="color:var(--sky);font-size:clamp(1.75rem,3vw,2.6rem);">since</div><div class="stat-label">自从…<br>+ 时间点</div><div class="stat-bar pill-sky"></div></div>
        <div class="stat-pill"><div class="stat-number" style="color:var(--violet);font-size:clamp(1.75rem,3vw,2.6rem);">for</div><div class="stat-label">持续…<br>+ 一段时间</div><div class="stat-bar pill-violet"></div></div>
      </div>
    </div>
  </div>

  <!-- 9 — Common mistakes (pillars layout, 2nd use) -->
  <div class="slide slide-3" data-slide="8">
    <div class="slide-inner">
      <div class="slide-header">
        <div class="header-pill">易错提醒</div>
        <h2>常见错误</h2>
      </div>
      <div class="cards-grid">
        <div class="pillar-card">
          <div class="card-icon pill-coral">✕</div>
          <h3>用错时间词</h3>
          <p>✕ I have seen him <strong>yesterday</strong>.<br>✓ I <strong>saw</strong> him yesterday.<br>有明确过去时间 → 用一般过去时。</p>
        </div>
        <div class="pillar-card">
          <div class="card-icon pill-lime">✕</div>
          <h3>忘了过去分词</h3>
          <p>✕ She has <strong>go</strong> home.<br>✓ She has <strong>gone</strong> home.<br>have / has 后面要用过去分词。</p>
        </div>
        <div class="pillar-card">
          <div class="card-icon pill-sky">✕</div>
          <h3>主谓不一致</h3>
          <p>✕ He <strong>have</strong> finished.<br>✓ He <strong>has</strong> finished.<br>第三人称单数用 has。</p>
        </div>
      </div>
    </div>
  </div>

  <!-- 10 — Encouragement (statement / quote layout) -->
  <div class="slide slide-5" data-slide="9">
    <div class="floating-pills">
      <div class="f-pill pill-coral"    style="width:88px;height:36px;top:10%;left:8%;transform:rotate(-15deg);font-size:0.6rem;">试试看</div>
      <div class="f-pill pill-lavender" style="width:100px;height:40px;top:15%;right:10%;transform:rotate(12deg);font-size:0.6rem;">慢慢来</div>
      <div class="f-pill pill-sky"      style="width:92px;height:38px;bottom:12%;left:12%;transform:rotate(8deg);font-size:0.6rem;">别怕错</div>
      <div class="f-pill pill-lime"     style="width:100px;height:42px;bottom:18%;right:8%;transform:rotate(-10deg);font-size:0.62rem;">多练习</div>
      <div class="f-pill pill-violet"   style="width:72px;height:72px;border-radius:50%;top:8%;left:40%;font-size:0.6rem;">加油</div>
      <div class="f-pill pill-peach"    style="width:80px;height:35px;bottom:8%;left:45%;transform:rotate(20deg);font-size:0.58rem;">开口说</div>
    </div>
    <div class="statement-box">
      <div class="quote-mark">&ldquo;</div>
      <blockquote>
        语法不是规则的牢笼，而是<span class="quote-highlight">表达的工具</span>。说错没关系——每一次开口，都让你离地道英语<span class="quote-highlight alt">更近一步</span>。
      </blockquote>
      <div class="attribution">语法是工具，不是牢笼 · 大胆开口</div>
    </div>
  </div>

  <!-- 11 — Your turn (split-with-visual layout) -->
  <div class="slide slide-9" data-slide="10">
    <div class="slide-inner">
      <div class="visual-side">
        <div class="visual-frame">
          <div class="frame-pattern"></div>
          <div class="frame-content" style="align-items:stretch;justify-content:center;">
            <div style="display:flex;flex-direction:column;gap:1.1rem;width:100%;padding:1.6rem;font-family:var(--font-body);font-size:1.25rem;line-height:1.55;color:var(--fg);">
              <div>1. I ______ (finish) my homework.</div>
              <div>2. She ______ (not / see) this film.</div>
              <div>3. ______ you ever ______ (be) to Beijing?</div>
            </div>
          </div>
        </div>
      </div>
      <div class="text-side">
        <h2>轮到你了</h2>
        <p>用现在完成时填空：<strong>have / has + 过去分词</strong>。</p>
        <p>检查三件事：主语对吗？过去分词对吗？时间词用对了吗？</p>
        <div class="text-pills">
          <div class="mini-pill pill-coral">already</div>
          <div class="mini-pill pill-lime">yet</div>
          <div class="mini-pill pill-sky">since</div>
          <div class="mini-pill pill-violet">for</div>
          <div class="mini-pill pill-yellow">ever</div>
        </div>
      </div>
    </div>
  </div>

  <!-- 12 — Closing -->
  <div class="slide slide-10" data-slide="11">
    <div class="deco-pills-closing">
      <div class="c-pill pill-lime"     style="width:96px;height:42px;top:15%;left:10%;transform:rotate(-12deg);font-size:0.62rem;">做得好</div>
      <div class="c-pill pill-sky"      style="width:90px;height:38px;top:20%;right:12%;transform:rotate(15deg);font-size:0.6rem;">继续加油</div>
      <div class="c-pill pill-lavender" style="width:96px;height:45px;bottom:20%;left:12%;transform:rotate(10deg);font-size:0.64rem;">多练习</div>
      <div class="c-pill pill-coral"    style="width:72px;height:72px;border-radius:50%;bottom:15%;right:15%;font-size:0.6rem;">再见</div>
      <div class="c-pill pill-violet"   style="width:92px;height:40px;top:50%;left:5%;transform:rotate(-20deg);font-size:0.6rem;">下节课见</div>
      <div class="c-pill pill-yellow"   style="width:86px;height:38px;top:45%;right:8%;transform:rotate(18deg);font-size:0.58rem;">常复习</div>
      <div class="c-pill pill-peach"    style="width:80px;height:35px;top:8%;left:50%;transform:rotate(5deg);font-size:0.58rem;opacity:0.7;">复习</div>
    </div>
    <div class="closing-content">
      <div class="closing-pill">下节课见</div>
      <h2>感谢村民们</h2>
      <div class="closing-line"></div>
      <div class="closing-sub">有问题随时问</div>
    </div>
  </div>
'''

DOTS = "\n".join(
    '  <div class="nav-dot{}" data-slide="{}"></div>'.format(" active" if i == 1 else "", i)
    for i in range(1, 12)
)

body = '''<body>

<div class="grain-overlay"></div>

<div class="presentation">
{slides}
</div>

<div class="nav-dots">
{dots}
</div>

<div class="slide-counter"><span id="current">01</span> / 11</div>
<div class="nav-hint">方向键切换</div>

<script>{script}</script>

</body>
</html>
'''.format(slides=SLIDES, dots=DOTS, script=script)

open(OUT, "w", encoding="utf-8").write(head + body)
print("wrote", OUT)
