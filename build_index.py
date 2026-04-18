import base64

D = '/Users/zhangweiting/Desktop/my vibe/'

def b64(filename):
    with open(D + filename, 'rb') as f:
        return 'data:image/png;base64,' + base64.b64encode(f.read()).decode()

bg    = b64('背景.png')
human = b64('人类.png')
robot = b64('机器人.png')

html = '''<!DOCTYPE html>
<html lang="zh">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>It\'s OUR Vibe.</title>
  <style>
    * { margin:0; padding:0; box-sizing:border-box; }
    html, body { width:100%; height:100%; overflow:hidden; }

    #hero {
      position:relative;
      width:100vw;
      height:100vh;
      overflow:hidden;
    }

    /* 背景 */
    #bg {
      position:absolute;
      inset:0;
      background: url("''' + bg + '''") center center / cover no-repeat;
    }

    /* 暗场幕布 */
    #curtain {
      position:absolute;
      inset:0;
      background:#1a1510;
      z-index:20;
      animation: curtainFade 2.6s ease forwards;
    }
    @keyframes curtainFade {
      0%   { opacity:1; }
      100% { opacity:0; pointer-events:none; }
    }

    /* 人类 — 右侧，从屏幕右边滑入，底部贴底 */
    #human {
      position:absolute;
      right:-2vw;
      bottom:0;
      width:52vw;
      max-width:800px;
      transform:translateX(22vw);
      opacity:0;
      animation: humanSlide 2.4s cubic-bezier(0.16,1,0.3,1) 1.8s forwards;
      z-index:5;
    }
    #human img { width:100%; display:block; }

    @keyframes humanSlide {
      0%   { transform:translateX(22vw); opacity:0; }
      100% { transform:translateX(0);    opacity:1; }
    }

    /* 机器人 — 左侧，从屏幕左边滑入，底部贴底 */
    #robot {
      position:absolute;
      left:-2vw;
      bottom:0;
      width:52vw;
      max-width:800px;
      transform:translateX(-22vw);
      opacity:0;
      animation: robotSlide 2.4s cubic-bezier(0.16,1,0.3,1) 1.8s forwards;
      z-index:5;
    }
    #robot img { width:100%; display:block; }

    @keyframes robotSlide {
      0%   { transform:translateX(-22vw); opacity:0; }
      100% { transform:translateX(0);     opacity:1; }
    }

    /* 指尖相触光晕 */
    #glow {
      position:absolute;
      left:50%;
      top:50%;
      transform:translate(-50%,-50%);
      z-index:8;
      width:160px;
      height:160px;
      border-radius:50%;
      background:radial-gradient(circle, rgba(255,235,150,0.6) 0%, rgba(255,200,80,0.15) 50%, transparent 72%);
      opacity:0;
      animation: glowPulse 3.2s ease-in-out 5s infinite;
    }
    @keyframes glowPulse {
      0%,100% { opacity:0; transform:translate(-50%,-50%) scale(0.6); }
      50%      { opacity:1; transform:translate(-50%,-50%) scale(1.4); }
    }

    /* 标题 */
    #title {
      position:absolute;
      top:50%;
      left:50%;
      transform:translate(-50%,-62%);
      z-index:10;
      text-align:center;
      opacity:0;
      animation: titleFade 2s ease 3.6s forwards;
    }
    @keyframes titleFade {
      0%   { opacity:0; transform:translate(-50%,-56%); }
      100% { opacity:1; transform:translate(-50%,-62%); }
    }

    #title h1 {
      font-family: Georgia, "Times New Roman", serif;
      font-size: clamp(2.6rem, 5.8vw, 5.6rem);
      font-weight: 400;
      letter-spacing: 0.08em;
      color: #2b1f10;
      text-shadow:
        0 2px 32px rgba(255,248,220,0.8),
        0 1px 6px rgba(180,140,80,0.25);
      line-height: 1.15;
    }

    /* 音乐提示 */
    #music-hint {
      position:absolute;
      bottom:2.4vh;
      left:50%;
      transform:translateX(-50%);
      z-index:15;
      display:flex;
      align-items:center;
      gap:9px;
      opacity:0;
      animation: titleFade 1.4s ease 5.6s forwards;
      cursor:pointer;
      user-select:none;
    }
    #music-hint span {
      font-family: Georgia, serif;
      font-size:0.8rem;
      letter-spacing:0.22em;
      color:#8a7355;
    }
    .wave-bar {
      width:3px;
      border-radius:2px;
      background:#8a7355;
      animation: waveAnim 1.1s ease-in-out infinite;
    }
    .wave-bar:nth-child(1){ height:7px;  animation-delay:0s; }
    .wave-bar:nth-child(2){ height:13px; animation-delay:0.14s; }
    .wave-bar:nth-child(3){ height:9px;  animation-delay:0.28s; }
    .wave-bar:nth-child(4){ height:15px; animation-delay:0.42s; }
    .wave-bar:nth-child(5){ height:7px;  animation-delay:0.56s; }
    @keyframes waveAnim {
      0%,100% { transform:scaleY(0.45); opacity:0.45; }
      50%      { transform:scaleY(1.2);  opacity:1; }
    }
    .wave-paused .wave-bar { animation-play-state:paused; }
  </style>
</head>
<body>

<div id="hero">
  <div id="curtain"></div>
  <div id="bg"></div>
  <div id="glow"></div>

  <div id="human"><img src="''' + human + '''" alt="" /></div>
  <div id="robot"><img src="''' + robot + '''" alt="" /></div>

  <div id="title">
    <h1>It\'s OUR Vibe.</h1>
  </div>

  <div id="music-hint" onclick="toggleMusic()">
    <div id="waveIcon" style="display:flex;gap:3px;align-items:center;">
      <div class="wave-bar"></div>
      <div class="wave-bar"></div>
      <div class="wave-bar"></div>
      <div class="wave-bar"></div>
      <div class="wave-bar"></div>
    </div>
    <span id="music-label">Saturn — Sleeping At Last</span>
  </div>
</div>

<audio id="bgm" loop preload="auto">
  <source src="saturn.mp3" type="audio/mpeg" />
</audio>

<script>
  const bgm = document.getElementById(\'bgm\');
  const waveIcon = document.getElementById(\'waveIcon\');
  const label = document.getElementById(\'music-label\');
  let playing = false;

  function fadeInBgm() {
    bgm.volume = 0;
    let v = 0;
    const t = setInterval(() => {
      v += 0.012;
      bgm.volume = Math.min(v, 0.75);
      if (v >= 0.75) clearInterval(t);
    }, 80);
  }

  function tryAutoPlay() {
    bgm.play().then(() => { playing = true; fadeInBgm(); }).catch(() => {});
  }

  function toggleMusic() {
    if (bgm.paused) {
      bgm.play(); playing = true;
      waveIcon.classList.remove(\'wave-paused\');
      label.textContent = \'Saturn — Sleeping At Last\';
    } else {
      bgm.pause(); playing = false;
      waveIcon.classList.add(\'wave-paused\');
      label.textContent = \'已暂停\';
    }
  }

  window.addEventListener(\'load\', () => setTimeout(tryAutoPlay, 2200));
  document.addEventListener(\'click\', () => {
    if (!playing && bgm.paused) bgm.play().then(() => { playing=true; fadeInBgm(); });
  }, { once: true });
</script>

</body>
</html>'''

with open(D + 'index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print('index.html written, size:', len(html) // 1024, 'KB')
