(() => {
const $ = (s, r = document) => r.querySelector(s);
const stage = $('.stage');
const slides = [...document.querySelectorAll('.slide')];
const steps = slides.map(() => 0);
let cur = 0;

/* ---------- simulation A: the context meter ----------
   The same panel on both context slides: narration line, first bar with a token scale, legend, then anything extra.
   Sizes are in thousands of tokens against a 1M window. Every turn re-reads the whole context, so cost per turn follows the fill. */
const CAT = {base:'System + tools', instr:'Instructions', req:'Request', files:'Files', out:'Output', talk:'Conversation', sum:'Summary', hand:'Handoff', sub:'Subagent answer'};
const GRAPH = '<div class="mgraph"><svg viewBox="0 0 1000 122" preserveAspectRatio="none" aria-hidden="true">' +
  '<path d="M0 18L200 18C450 20 700 70 1000 112" stroke="#4ade80"/><path d="M0 44L1000 92" stroke="#60a5fa"/><path d="M0 112L1000 8" stroke="#fbbf24"/></svg>' +
  '<div class="gcover"></div><b style="top:2%;color:#4ade80">performance</b><b style="top:23%;color:#60a5fa">speed</b><b style="top:72%;color:#fbbf24">cost per turn</b></div>';
function meter(el, cfg) {
  const legend = `<div class="mlegend">${Object.keys(CAT).map(c => `<span><i class="c-${c}"></i>${CAT[c]}</span>`).join('')}</div>`;
  const scale = '<div class="mscale"><em>smart zone</em>' + [0, 200, 400, 600, 800, 1000].map(k => `<i style="left:${k / 10}%">${k === 1000 ? '1M' : k ? k + 'k' : '0'}</i>`).join('') + '</div>';
  /* optional chat beside the first bar: each line carries the colour of the segment it adds, and its size */
  const chat = cfg.chat ? '<div class="mchat"><div class="mchd">The session, as you see it</div><div class="mcbody">' +
    cfg.chat.map(c => `<div class="mcl${c.you ? ' you' : ''}${c.c ? '' : ' plain'}" data-from="${c.from}" data-until="${c.until == null ? 99 : c.until}"><i class="c-${c.c || 'none'}"></i><span>${c.html}</span><em>${c.k ? '+' + c.k + 'k' : ''}</em></div>`).join('') + '</div></div>' : '';
  el.classList.toggle('split', !!cfg.chat); el.classList.toggle('multi', cfg.bars.length > 1);
  el.innerHTML = '<div class="mlog"></div>' + chat + cfg.bars.map((b, i) => (b.before || '') +
    `<div class="mbar${b.mini ? ' mini' : ''}"><div class="mhead"><span>${b.name}</span><span class="mstats">` +
    (b.plain || cfg.points ? '' : 'recall of early details<b class="mrec"></b><u>·</u>cost per turn<b class="mcost"></b><u>·</u>') + '<b class="mpct"></b></span></div>' +
    `<div class="mwrap"><div class="mtrack">${b.segs.map(s => `<div class="seg c-${s.c}${s.k < (cfg.chat ? 150 : 100) ? ' sm' : ''}"><span>${s.l}</span></div>`).join('')}${(b.notes || []).map(n => `<em class="mnote">${n.html}</em>`).join('')}<i class="scan"></i></div>${i === 0 ? scale + (cfg.points ? GRAPH : '') + '<div class="mzone"></div>' : ''}</div></div>` +
    (i === 0 ? legend : '')).join('') +
    (cfg.points ? `<ul class="mpts">${cfg.points.map(p => `<li data-from="${p.from}">${p.html}</li>`).join('')}</ul>` : '') +
    (cfg.after ? `<div class="mafter rev r1">${cfg.after}</div>` : '');
  const bars = [...el.querySelectorAll('.mbar')];
  return {
    max: cfg.log.length - 1,
    render(step) {
      cfg.bars.forEach((b, i) => {
        let total = 0;
        const segEls = bars[i].querySelectorAll('.seg');
        b.segs.forEach((s, j) => {
          const on = step >= (s.from || 0) && (s.until == null || step < s.until);
          segEls[j].style.width = on ? s.k / 10 + '%' : '0';
          if (on) total += s.k;
        });
        bars[i].querySelectorAll('.mnote').forEach((e, j) => { const n = b.notes[j]; e.classList.toggle('on', step >= n.from && (n.until == null || step < n.until)); });
        const shown = step >= (b.from || 0), dim = b.dimAt != null && step >= b.dimAt;
        bars[i].querySelector('.mpct').textContent = total + 'k of 1M tokens';
        bars[i].classList.toggle('off', !shown);
        bars[i].classList.toggle('dimmed', dim);
        const r = bars[i].querySelector('.mrec');
        if (r) {
          const [txt, cls] = (b.recall && b.recall[step]) || ['sharp', ''];
          r.textContent = txt; r.className = 'mrec ' + cls;
          const x = Math.max(1, Math.round(total / 80)), c = bars[i].querySelector('.mcost');
          c.textContent = x + '×'; c.className = 'mcost ' + (x >= 6 ? 'low' : x >= 4 ? 'mid' : '');
        }
        const scan = bars[i].querySelector('.scan');
        scan.classList.remove('go'); scan.style.width = total / 10 + '%';
        if (shown && !dim && !still) { void scan.offsetWidth; scan.classList.add('go'); }
        if (i === 0 && cfg.points) $('.gcover', el).style.left = total / 10 + '%';
      });
      $('.mwrap', el).classList.toggle('zone', step >= (cfg.zoneFrom || 0));
      el.querySelectorAll('.mpts li').forEach(li => li.classList.toggle('on', step >= +li.dataset.from));
      el.querySelectorAll('.mcl').forEach(l => l.classList.toggle('on', step >= +l.dataset.from && step < +l.dataset.until));
      const cb = $('.mcbody', el);
      if (cb) cb.classList.toggle('more', cb.scrollHeight > cb.clientHeight + 2);
      if (cb) cb.scrollTo({top: cb.scrollHeight, behavior: still || document.hidden ? 'auto' : 'smooth'});
      $('.mlog', el).textContent = cfg.log[step];
    }
  };
}

/* ---------- simulation C: the orchestrator's board ---------- */
function board(el) {
  const R = (w, t, s, wait, next, chg) => ({w, t, s, wait, next, chg});
  const S = [
    {cmd:'/orchestrator', out:'read LOCAL.md, BOARD.md, CHARTER.md · sweep: nothing changed',
     rows:[R('toy-orc-1','#1 QC','working','','build, test first'), R('toy-orc-2','#2 Doublets','working','','build, test first'), R('toy-orc-3','#3 Integrate','blocked','#2','launch when #2 merges')]},
    {cmd:'sweep', out:'2 changes',
     rows:[R('toy-orc-1','#1 QC','done','review','PR #11 open, bot requested',1), R('toy-orc-2','#2 Doublets','decision','you: D1','',1), R('toy-orc-3','#3 Integrate','blocked','#2','launch when #2 merges')],
     dec:'<b>D1</b> · toy-orc-2 · P07 has 18% predicted doublets; the others have 4 to 7%.<br>&nbsp;&nbsp;a) remove with the default threshold&nbsp;&nbsp; b) set the threshold per sample&nbsp;&nbsp; c) flag P07 and stop'},
    {cmd:'D1 b', out:'D1 → b · sent to toy-orc-2 · logged with today\'s date',
     rows:[R('toy-orc-1','#1 QC','done','review','PR #11 open, bot requested'), R('toy-orc-2','#2 Doublets','working','','per-sample threshold',1), R('toy-orc-3','#3 Integrate','blocked','#2','launch when #2 merges')]},
    {cmd:'sweep', out:'3 changes · #1 and #2 merged, rows retired · toy-orc-3 launched',
     rows:[R('toy-orc-3','#3 Integrate','working','','build, test first',1), R('toy-orc-4','#4 Cluster','blocked','#3','launch when #3 merges',1)]}
  ];
  return {
    max: S.length - 1,
    render(step) {
      const d = S[step];
      el.innerHTML = `<div class="cmd">${d.cmd}</div><div class="out">${d.out}</div>` +
        '<table><tr><th>Worker</th><th>Ticket</th><th>State</th><th>Waiting on</th><th>Next</th></tr>' +
        d.rows.map(r => `<tr class="${r.chg ? 'chg' : ''}"><td>${r.w}</td><td>${r.t}</td><td class="s-${r.s}">${r.s}</td><td>${r.wait || '·'}</td><td>${r.next || '·'}</td></tr>`).join('') +
        '</table>' + (d.dec ? `<div class="dec">${d.dec}</div>` : '<div class="out">No open decisions.</div>');
    }
  };
}

/* ---------- stepped scenes (loop, session per ticket, orchestrator) ----------
   Each right-arrow plays one beat. Landing on a later step (going back, the menu, printing) shows the earlier beats already finished. */
const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
let still = calm;
function scene(setup, beats, auto) {
  return el => {
    let run = null, last = -1;
    const slide = el.closest('.slide');
    return {
      max: auto ? 0 : beats.length - 1,
      render(step) {
        if (run) run.dead = true;
        const me = run = {dead: false};
        const animate = !still && (auto || step === 0 || step === last + 1);
        last = step;
        let c = setup(el, slide);
        const t = {fast: true};
        t.sleep = ms => new Promise((res, rej) => t.fast ? res() : setTimeout(() => me.dead || slides[cur] !== slide ? rej(0) : res(), ms));
        t.type = async (node, text, ms = 24) => {
          if (t.fast) { node.append(text); return; }
          node.classList.add('caret');
          for (const ch of text) { node.append(ch); await t.sleep(ms); }
          node.classList.remove('caret');
        };
        (async () => {
          if (auto) {   /* plays every beat by itself and starts over, until the slide is left */
            t.fast = !animate;
            for (;;) {
              for (const b of beats) { await b(c, t); await t.sleep(700); }
              if (t.fast) break;
              await t.sleep(2800); c = setup(el, slide);
            }
          } else for (let k = 0; k <= step; k++) { t.fast = !(animate && k === step); await beats[k](c, t); }
        })().catch(() => {});
      }
    };
  };
}
const tl = (body, html, cls = '') => { const d = document.createElement('div'); d.className = 'tl ' + cls; d.innerHTML = html; body.append(d); body.scrollTop = body.scrollHeight; return d; };
const termHTML = (ctx, left, effort) => '<div class="tb"></div><div class="sl stl"><span class="cy">~/scrna-toy</span><span class="pu">[toy-qc-1]</span> <span class="k">│</span> <span class="bl">Opus</span> ' +
  (effort ? '<span class="k">effort:</span><span class="ma">high</span> ' : '') + `<span class="k">ctx:</span><span class="gr" data-ctx>${ctx}%</span> <span class="k">5h-left:</span><span class="gr">${left}%</span></div>`;
const runTool = async (c, t, name, arg, res) => {
  const l = tl(c.body, `<span class="dot working"></span> <span class="k">${name}</span> ${arg} `);
  await t.sleep(600);
  l.firstChild.className = 'dot done'; if (res) l.insertAdjacentHTML('beforeend', res);
};

/* loop slide: a prompt, the loop turns once per tool call, an answer, then the next prompt. Plays by itself and repeats. */
const loopTurn = async (c, t, name, arg, res, ctx) => {
  const hot = i => c.rects.forEach((r, j) => r.classList.toggle('hot', i === j));
  hot(0); await t.sleep(280); hot(1); await t.sleep(280); hot(2);
  await runTool(c, t, name, arg, res);
  hot(3); c.ctx.textContent = ctx + '%'; await t.sleep(380); hot(-1);
};
const ask = async (c, t, text) => { c.you.classList.add('hot'); await t.type(tl(c.body, '', 'in'), text); await t.sleep(350); c.you.classList.remove('hot'); };
const loopterm = scene((el, slide) => {
  el.innerHTML = termHTML(9, 82, false);
  const rects = [...slide.querySelectorAll('.loop rect:not(.you)')], you = slide.querySelector('.loop rect.you');
  [...rects, you].forEach(r => r.classList.remove('hot'));
  return {body: el.firstChild, ctx: el.querySelector('[data-ctx]'), rects, you};
}, [
  async (c, t) => { await ask(c, t, 'Run QC on the 8 toy samples'); },
  async (c, t) => { await loopTurn(c, t, 'Read', 'config/qc.yaml', '', 12); await loopTurn(c, t, 'Bash', 'python src/qc.py --samples 8', '', 21); await loopTurn(c, t, 'Bash', 'pytest tests/test_qc.py', '<span class="ok">6 passed</span>', 25); },
  async (c, t) => { await t.type(tl(c.body, ''), 'QC done. 41,280 of 60,112 cells remain.', 14); await t.sleep(900); },
  async (c, t) => { await ask(c, t, 'Plot cells kept per sample'); },
  async (c, t) => { await loopTurn(c, t, 'Read', 'results/qc.tsv', '', 28); await loopTurn(c, t, 'Write', 'figures/qc_kept.png', '', 31); },
  async (c, t) => { await t.type(tl(c.body, ''), 'Saved figures/qc_kept.png.', 14); }
], true);

/* session-per-ticket slide: the session waits in the terminal, the phone picks it up, the answer lands back in the same session */
const ASK = 'QC is done for all 8 samples. Tests pass. Push the branch and open a pull request?';
const remote = scene((el, slide) => {
  el.innerHTML = termHTML(31, 78, true);
  const c = {body: el.firstChild, link: slide.querySelector('.rclink'), phone: slide.querySelector('.phone')};
  c.state = c.phone.querySelector('.hd i'); c.msgs = c.phone.querySelector('.msgs'); c.inp = c.phone.querySelector('.inp');
  c.link.classList.remove('on'); c.phone.classList.add('off');
  c.state.textContent = ''; c.msgs.innerHTML = ''; c.inp.textContent = 'Reply…'; c.inp.classList.remove('typing', 'caret');
  c.bub = (cls, text) => c.msgs.insertAdjacentHTML('beforeend', `<div class="bub ${cls} pop">${text}</div>`);
  return c;
}, [
  async (c, t) => { await t.type(tl(c.body, ''), ASK, 12); c.wait = tl(c.body, '<span class="dot waiting"></span> <span class="k">waiting for you</span>'); },
  async (c, t) => { c.link.classList.add('on'); await t.sleep(500); c.phone.classList.remove('off'); c.state.textContent = 'waiting for you'; c.bub('ag', ASK); },
  async (c, t) => {
    c.inp.textContent = ''; c.inp.classList.add('typing');
    await t.type(c.inp, 'Yes, and request the bot.', 45); await t.sleep(350);
    c.inp.textContent = 'Reply…'; c.inp.classList.remove('typing'); c.bub('me', 'Yes, and request the bot.'); c.state.textContent = '';
    await t.sleep(500); c.wait.remove(); tl(c.body, 'Yes, and request the bot.', 'in');
  },
  async (c, t) => {
    await runTool(c, t, 'Bash', 'git push -u origin toy-qc-1'); await runTool(c, t, 'Bash', 'gh pr create');
    await t.type(tl(c.body, ''), 'PR #11 is open. Review requested.', 14); c.bub('ag', 'PR #11 is open. Review requested.');
  }
]);

/* grilling slide: a round of questions with options and a recommended answer, the answers typed back, a second round, then the spec */
const grill = scene(el => { el.innerHTML = termHTML(6, 91, true); return {body: el.firstChild}; }, (() => {
  const say = async (c, t, html, cls = '', ms = 240) => { tl(c.body, html, cls + ' pop'); await t.sleep(ms); };
  const q = async (c, t, n, text, opts, rec) => {
    await say(c, t, `<span class="qh">Q${n}. ${text}</span>`); await say(c, t, opts, 'opt');
    await say(c, t, `<span class="rec">Recommended: ${rec}</span>`, 'opt', 500);
  };
  const me = async (c, t, text) => { await t.type(tl(c.body, '', 'in'), text, 30); await t.sleep(300); };
  return [
    async (c, t) => {
      await me(c, t, '/grill-me Find what differs between responders and non-responders.');
      await say(c, t, '<span class="k">Before any code: three questions. Answer by letter, or in your own words.</span>', '', 500);
      await q(c, t, 1, 'QC thresholds?', 'a) one global cutoff &nbsp; b) per sample, from each sample\'s distribution &nbsp; c) per patient', 'b. Biopsies differ in quality.');
      await q(c, t, 2, 'What is the batch key for integration?', 'a) sample &nbsp; b) patient &nbsp; c) sequencing run', 'a, with patient kept as a covariate.');
      await q(c, t, 3, 'Responders vs non-responders: what is the unit?', 'a) cells &nbsp; b) patients, by pseudobulk', 'b. The sample size is 8 patients, not 60,000 cells.');
    },
    async (c, t) => { await me(c, t, '1b. 2a, and keep patient as a covariate. 3b.'); },
    async (c, t) => {
      await t.sleep(400); c.body.innerHTML = '';
      await say(c, t, '<span class="k">Round 1 recorded: 1b · 2a, patient as covariate · 3b. Two follow-ups from your answers:</span>', '', 500);
      await q(c, t, 4, 'Pseudobulk: minimum cells per patient per cell type?', 'a) 10 &nbsp; b) 30 &nbsp; c) no minimum', 'b. Below that, drop the cell type for that patient.');
      await q(c, t, 5, 'P07 has a third of the cells of the others.', 'a) keep &nbsp; b) exclude &nbsp; c) flag it, decide after QC', 'c. Excluding now loses 1 of 8 patients.');
    },
    async (c, t) => {
      await me(c, t, '4b. 5c, and show me its QC plots first.');
      await say(c, t, '<span class="ok">No open questions.</span> Writing docs/spec.md: 5 decisions, each with its reason.', '', 300);
    }
  ];
})());

/* orchestrator slide: briefs go out, a pull request goes to GitHub, one decision comes back to me and its answer returns */
const dispatch = scene(el => {
  el.querySelectorAll('.pkt').forEach(p => p.remove());
  const nodes = [...el.querySelectorAll('.node')];   /* document order: me, orchestrator, three workers, github */
  const c = {el, me: nodes[0], o: nodes[1], w: nodes.slice(2, 5), gh: nodes[5], dots: [...el.querySelectorAll('.wk .dot')]};
  c.dots.forEach(d => d.className = 'dot');
  return c;
}, (() => {
  const send = async (c, t, from, to, text, cls = '') => {
    if (t.fast) return;
    const p = document.createElement('div'); p.className = 'pkt ' + cls; p.textContent = text; c.el.append(p);
    const at = n => `translate(${n.offsetLeft + n.offsetWidth / 2}px,${n.offsetTop + n.offsetHeight / 2}px) translate(-50%,-50%)`;
    await p.animate([{transform: at(from), opacity: 0}, {opacity: 1, offset: .15}, {opacity: 1, offset: .85}, {transform: at(to), opacity: 0}], {duration: 1000, easing: 'cubic-bezier(.4,0,.2,1)'}).finished;
    p.remove();
  };
  return [
    async () => {},
    async (c, t) => {
      await send(c, t, c.me, c.o, 'start');
      await Promise.all(c.w.map(async (w, i) => { await t.sleep(i * 220); await send(c, t, c.o, w, 'brief'); c.dots[i].className = 'dot working'; }));
    },
    async (c, t) => {
      await send(c, t, c.w[0], c.gh, 'PR #11'); c.dots[0].className = 'dot done'; await t.sleep(300);
      c.dots[1].className = 'dot waiting';
      await send(c, t, c.w[1], c.o, 'D1?', 'q'); await send(c, t, c.o, c.me, 'D1?', 'q');
    },
    async (c, t) => { await send(c, t, c.me, c.o, 'D1 b'); await send(c, t, c.o, c.w[1], 'b'); c.dots[1].className = 'dot working'; }
  ];
})());

const session = until => [
  {c:'base', l:'System + tools', k:20}, {c:'instr', l:'Instructions', k:5},
  {c:'req', l:'Request', k:5, from:1, until}, {c:'files', l:'Files', k:45, from:1, until},
  {c:'out', l:'Output', k:45, from:2, until}, {c:'talk', l:'Conversation', k:30, from:2, until},
  {c:'files', l:'More files', k:100, from:3, until}, {c:'out', l:'More output', k:80, from:3, until},
  {c:'out', l:'Failed attempts', k:230, from:4, until}, {c:'talk', l:'More conversation', k:240, from:5, until}];
const SIMS = {
  meter8: el => meter(el, {
    zoneFrom: 6,
    chat: [
      {c:'base', from:0, k:20, html:'system prompt, tool definitions'},
      {c:'instr', from:0, k:5, html:'CLAUDE.md'},
      {c:'req', from:1, until:7, k:5, you:1, html:'run QC on the 8 biopsies'},
      {c:'files', from:1, until:7, k:45, html:'Read load_data.py, config.yaml'},
      {c:'out', from:2, until:7, k:45, html:'Bash run_qc.py: the whole log'},
      {c:'talk', from:2, until:7, you:1, html:'why a 15% mito cutoff?'},
      {c:'talk', from:2, until:7, k:30, html:'it explains; you settle on 10%'},
      {c:'req', from:3, until:7, you:1, html:'also fix the plotting bug'},
      {c:'files', from:3, until:7, k:100, html:'Read plots.py and 14 more files'},
      {c:'out', from:3, until:7, k:80, html:'Edit plots.py, rerun, long output'},
      {c:'out', from:4, until:7, k:80, html:'✗ KeyError: \'sample\' · retry'},
      {c:'out', from:4, until:7, k:70, html:'✗ empty figure · retry'},
      {c:'out', from:4, until:7, k:80, html:'✗ wrong axis · retry'},
      {c:'talk', from:5, until:7, you:1, html:'no, the other plot'},
      {c:'talk', from:5, until:7, you:1, html:'still wrong, check the units'},
      {c:'talk', from:5, until:7, k:240, html:'… an hour of back and forth'},
      {c:'sum', from:7, k:70, html:'Compacted: a summary replaces the conversation'},
      {from:7, html:'not kept: the cutoff discussion, the error messages'}],
    bars: [{name:'One session', segs: [...session(7), {c:'sum', l:'Summary', k:70, from:7}]}],
    points: [
      {from:2, html:'<b>Every turn re-reads the whole context.</b>'},
      {from:3, html:'<b>Performance drops:</b> early details get missed.'},
      {from:4, html:'<b>Each turn costs more</b> and takes longer.'},
      {from:6, html:'<b style="color:#4ade80">Stay in the smart zone:</b> cheaper, faster, sharper.'},
      {from:7, html:'<b>Compaction frees space</b> but drops detail.'}],
    log: ['Before you type anything: system prompt, connected tools, project instructions.',
          'Your request: "run QC on the 8 biopsies". It reads the loader and the config.',
          'It runs QC and the whole log lands in context. You discuss thresholds.',
          'A second task in the same session: "also fix the plotting bug".',
          'Failed attempts, and their error output, stay in context.',
          'An hour in: 800k tokens, re-read on every single turn.',
          'Ideally most of the work happens in the first 200k: the smart zone.',
          'The usual answer is compaction: the session is replaced by a summary of itself.']
  }),
  meter9: el => meter(el, {
    after: '<b>What you type</b><br><q>"Write a handoff I can pick up in a new session, and give me the prompt to paste into a fresh one."</q><br><span>A handoff skill turns this into one command; the plain sentence works just as well.</span>',
    chat: [
      {c:'talk', from:0, until:2, you:1, html:'no, the other plot'},
      {c:'talk', from:0, until:2, you:1, html:'still wrong, check the units'},
      {c:'talk', from:0, until:2, html:'… an hour of back and forth'},
      {c:'req', from:1, until:2, you:1, html:'write a handoff for a new session'},
      {c:'hand', from:1, until:2, html:'Write HANDOFF.md'},
      {from:2, html:'new session'},
      {c:'base', from:2, k:20, html:'system prompt, tool definitions'},
      {c:'instr', from:2, k:5, html:'CLAUDE.md'},
      {c:'hand', from:2, k:10, html:'Read HANDOFF.md'},
      {c:'req', from:2, k:5, you:1, html:'continue: fix the plotting bug'},
      {c:'sub', from:3, html:'Agent: find where sample IDs change'},
      {from:3, until:4, html:'subagent reading 40 files in its own window …'},
      {c:'sub', from:4, k:10, html:'← renamed in load_data.py:88'}],
    bars: [
      {name:'Session 1', dimAt:2, segs: session().map(s => ({...s, from:0})), recall: Array(5).fill(['thinning','low'])},
      {name:'Session 2, fresh', from:2, mini:true,
       before:'<div class="hand rev r1"><span><b>HANDOFF.md</b> &nbsp; Start here · Built · Decided · Open points · Next steps</span></div>',
       segs:[{c:'base',l:'System + tools',k:20,from:2},{c:'instr',l:'Instructions',k:5,from:2},{c:'hand',l:'Handoff',k:10,from:2},{c:'req',l:'Request',k:5,from:2},{c:'sub',l:'Answer',k:10,from:4}],
       notes:[{from:2, until:4, html:'← starts from the handoff alone, not the 800k'},{from:4, html:'← only the 10k answer comes back: still fresh'}]},
      {name:'Subagent: its own window', from:3, mini:true, plain:true,
       segs:[{c:'base',l:'System + tools',k:20,from:3,until:4},{c:'req',l:'Brief',k:5,from:3,until:4},{c:'files',l:'40 files read',k:300,from:3,until:4}],
       notes:[{from:3, until:4, html:'← the reading fills this window, not the main session'},{from:4, html:'window discarded: the 325k of reading never reaches the main session'}]}],
    log: ['800k tokens in, and the work is not finished.',
          'Write a handoff: the agent writes what a new session needs into a file.',
          'A fresh session starts from that file alone: 40k tokens, back in the smart zone.',
          'A task needs wide reading? Delegate: a subagent reads 40 files in its own window.',
          'Only its answer returns, and the window is discarded. The main session stays fresh.']
  }),
  board, loopterm, remote, dispatch, grill
};

/* ---------- deck engine ---------- */
slides.forEach(s => {
  s._max = +(s.dataset.steps || 0);
  const f = SIMS[s.dataset.sim];
  if (f) { const c = f($('.sim', s)); s._max = c.max; s._render = c.render; }
});
function apply(i) {
  const s = slides[i];
  for (let k = 1; k <= s._max; k++) s.classList.toggle('ge' + k, steps[i] >= k);
  if (s._render) s._render(steps[i]);
}
function foot() {
  const s = slides[cur];
  $('#secbtn').textContent = s.dataset.sec + (s.dataset.stage ? ' · ' + s.dataset.stage : '');
  $('#count').textContent = ` ${cur + 1} / ${slides.length} `;
  $('#bar').style.width = ((cur + 1) / slides.length * 100) + '%';
  $('#dots').innerHTML = s._max ? Array.from({length: s._max + 1}, (_, k) => `<i class="${k <= steps[cur] ? 'd' : ''}"></i>`).join('') : '';
  document.querySelectorAll('.menu a').forEach((a, i) => a.classList.toggle('cur', i === cur));
}
function go(i, atEnd) {
  i = Math.max(0, Math.min(slides.length - 1, i));
  slides.forEach(x => x.classList.remove('out'));
  const old = slides[cur];
  old.classList.remove('on');
  if (i !== cur && !still) { old.classList.add('out'); setTimeout(() => old.classList.remove('out'), 480); }
  cur = i; steps[i] = atEnd ? slides[i]._max : 0;
  apply(i); slides[i].classList.add('on'); foot();
  history.replaceState(null, '', '#' + (i + 1));
}
function next() { if (steps[cur] < slides[cur]._max) { steps[cur]++; apply(cur); foot(); } else if (cur < slides.length - 1) go(cur + 1); }
function prev() { if (steps[cur] > 0) { steps[cur]--; apply(cur); foot(); } else if (cur > 0) go(cur - 1, true); }

/* menu */
const menu = $('#menu');
const secs = [...new Set(slides.map(s => s.dataset.sec))];
menu.innerHTML = secs.map(sec => `<div><h4>${sec}</h4>` +
  slides.map((s, i) => s.dataset.sec === sec ? `<a data-i="${i}"><b>${i + 1}</b>${s.dataset.title}</a>` : '').join('') + '</div>').join('');
const toggleMenu = on => menu.classList.toggle('open', on);
menu.addEventListener('click', e => { const a = e.target.closest('a'); if (a) go(+a.dataset.i); toggleMenu(false); });
$('#secbtn').onclick = () => toggleMenu();
$('#prevb').onclick = prev; $('#nextb').onclick = next;
document.querySelectorAll('[data-go]').forEach(el => el.onclick = () => go(slides.findIndex(s => s.dataset.title === el.dataset.go)));

addEventListener('keydown', e => {
  if (e.metaKey || e.ctrlKey || e.altKey) return;
  const k = e.key;
  if (k === 'Escape') return toggleMenu(false);
  if (k === 'm' || k === 'M') return toggleMenu();
  if (menu.classList.contains('open')) return;
  if (['ArrowRight', 'PageDown', ' ', 'Enter'].includes(k)) { e.preventDefault(); next(); }
  else if (['ArrowLeft', 'PageUp', 'Backspace'].includes(k)) { e.preventDefault(); prev(); }
  else if (k === 'Home') go(0);
  else if (k === 'End') go(slides.length - 1);
  else if (k === 'r' || k === 'R') { steps[cur] = 0; apply(cur); foot(); }
  else if (k === 'f' || k === 'F') { document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen(); }
});

/* ladder slide: each rung shows how many chose it in the survey's first question (pick all that apply), and the most-chosen
   rung or rungs are outlined. See rungFromSurvey below: built-in numbers at load, live ones as they arrive. Nothing to press. */
const rungs = [...document.querySelectorAll('.ladder div')];
const ladderSlide = rungs[0].closest('.slide');
try { localStorage.removeItem('deck.rung'); } catch (e) {}

/* survey results: while "What the room said" is on screen, fetch poll-live.json (tools/poll_watch.py) every few seconds
   and move the bars. Opened from file://, or no watcher, or anything odd: keep what was built in, silently. */
const pollSlide = slides.find(s => s.dataset.title === 'What the room said');
/* the ladder's counts: the first chart's rows that are rungs; no answers, no counts */
const RUNG = {'Chat': 1, 'Agent in editor': 2, 'Desktop app': 3, 'Agent in terminal': 4, 'Several agents': 5, 'Orchestrator': 6};
function rungFromSurvey() {
  const c = rungs.map(() => 0);
  if (pollSlide) pollSlide.querySelector('.pq').querySelectorAll('.prow').forEach(r => {
    const n = RUNG[r.querySelector('span').textContent];
    if (n) c[n - 1] = +r.querySelector('em').textContent || 0;
  });
  const total = pollSlide ? parseInt(pollSlide.querySelector('.pn').textContent) || 0 : 0, top = Math.max(...c);
  ladderSlide.classList.toggle('has-here', total > 0);
  rungs.forEach((r, i) => {
    let e = r.querySelector('.youare');
    const lead = total > 0 && top > 0 && c[i] === top;
    r.classList.toggle('here', lead);
    if (!total) { if (e) e.remove(); return; }
    if (!e) { e = document.createElement('em'); e.className = 'youare'; r.appendChild(e); }
    e.classList.toggle('lead', lead);
    e.textContent = `${c[i]} of ${total}`;
  });
}
rungFromSurvey();
if (pollSlide && location.protocol.startsWith('http')) {
  const cards = [...pollSlide.querySelectorAll('.pq')];
  let last = '', tick = 0;
  const show = d => {
    if (!d || !Array.isArray(d.qs) || d.qs.length !== cards.length) return;
    d.qs.forEach((q, i) => {
      const rows = cards[i].querySelectorAll('.prow');
      if (!q.w || q.w.length !== rows.length) return;
      const by = q.w.map((w, j) => j).sort((a, b) => (+q.w[b] || 0) - (+q.w[a] || 0) || a - b);  // biggest bar first
      rows.forEach((r, j) => {
        r.style.order = by.indexOf(j) + 1;
        r.classList.toggle('top', !!q.top[j]);
        r.querySelector('b').style.width = (+q.w[j] || 0) + '%';
        r.querySelector('em').textContent = q.labs[j];
      });
      const h = cards[i].querySelector('h3');
      let k = h.querySelector('small');
      if (q.kind && !k) { k = document.createElement('small'); h.appendChild(k); }
      if (k) q.kind ? k.textContent = q.kind : k.remove();
    });
    pollSlide.querySelector('.poll').classList.toggle('empty', !d.n);
    pollSlide.querySelector('.pn').textContent = d.note;
    rungFromSurvey();
  };
  setInterval(() => {
    if (slides[cur] !== pollSlide && slides[cur] !== ladderSlide) return (tick = 0);  // the ladder's marker follows the same numbers
    if (tick++ % 3) return;  // on arrival, then every 3 s
    fetch('poll-live.json', {cache: 'no-store'})
      .then(r => r.status === 200 ? r.text() : '')
      .then(t => { if (t && t !== last) { show(JSON.parse(t)); last = t; } })
      .catch(() => {});
  }, 1000);
}

/* Tips and tricks: the keep-warm row counts down, a second at a time, while its slide is on screen */
const clocks = [...document.querySelectorAll('.tv-clock')].map(e => ({e, s: +e.dataset.s, slide: e.closest('.slide')}));
if (clocks.length) setInterval(() => clocks.forEach(c => {
  c.s = c.slide.classList.contains('on') && c.s > 0 ? c.s - 1 : +c.e.dataset.s;
  c.e.textContent = Math.floor(c.s / 60) + ':' + String(c.s % 60).padStart(2, '0');
}), 1000);

/* optional real screenshots: drop a file into assets/ and it replaces the mock-up */
document.querySelectorAll('img.slot').forEach(img => {
  const ok = () => img.parentElement.classList.add('has-img');
  if (img.complete && img.naturalWidth) ok(); else img.addEventListener('load', ok);
});

/* the root element's size, not innerWidth: on phones innerWidth can report a wider layout than the screen, which cropped the slide */
const fit = () => { const d = document.documentElement; stage.style.setProperty('--s', Math.min(d.clientWidth / 1280, d.clientHeight / 720)); };
addEventListener('resize', fit); fit();
addEventListener('beforeprint', () => { still = true; slides.forEach((s, i) => { steps[i] = s._max; apply(i); }); });
addEventListener('afterprint', () => { still = calm; });
addEventListener('hashchange', () => { const n = +location.hash.slice(1); if (n && n - 1 !== cur) go(n - 1); });
/* Why orchestrate, press 2: each question that lands in the head adds load; it drains in the gaps between them */
(() => {
  let load = 10, last = performance.now();
  document.addEventListener('animationiteration', e => { if (e.animationName === 'wpass') load = Math.min(48, load + 9); });
  const tick = t => {
    load += (10 - load) * Math.min(1, 0.3 * (t - last) / 1000); last = t;
    const f = slides[cur].querySelector('.swarm .hfill i');
    if (f) f.style.setProperty('--load', load.toFixed(1) + '%');
    requestAnimationFrame(tick);
  };
  requestAnimationFrame(tick);
})();
/* touch: tap the right two thirds for next, the left third for back; a sideways swipe does the same.
   Links, buttons and the menu keep their own behaviour; nothing happens while the page is pinch-zoomed. */
(() => {
  let t0 = null;
  addEventListener('touchstart', e => { t0 = e.touches.length === 1 ? {x: e.touches[0].clientX, y: e.touches[0].clientY, t: e.timeStamp} : null; }, {passive: true});
  addEventListener('touchend', e => {
    if (!t0 || e.touches.length) { t0 = null; return; }
    const c = e.changedTouches[0], dx = c.clientX - t0.x, dy = c.clientY - t0.y, dt = e.timeStamp - t0.t;
    t0 = null;
    if (window.visualViewport && visualViewport.scale > 1.01) return;
    if (e.target.closest && e.target.closest('a,button,[data-go],.menu')) return;
    if (Math.abs(dx) > 40 && Math.abs(dx) > 1.5 * Math.abs(dy)) { dx < 0 ? next() : prev(); return; }
    if (Math.abs(dx) < 10 && Math.abs(dy) < 10 && dt < 500) { c.clientX < document.documentElement.clientWidth / 3 ? prev() : next(); }
  }, {passive: true});
})();
window.deck = {go, next, prev, slides};
go((+location.hash.slice(1) || 1) - 1);
})();
