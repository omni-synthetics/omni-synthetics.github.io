#!/usr/bin/env python3
"""Generate Omni Synthetics product pages into products/.

Usage (from the repo root):  python3 _tools/build_products.py products

Edit product copy here, not in the generated HTML, then re-run.
Photos: put files in products/img/ and list them in the product's "photos"
field, in gallery order, e.g. photos=["sparehead-1.jpg", "sparehead-2.jpg"].
Slots without a photo show a placeholder. Captions come from "captions".
"""
import json, html, sys, os

OUT = sys.argv[1]
LOGO = '<svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="40" fill="none" stroke="currentColor" stroke-width="10"/><circle cx="50" cy="50" r="14" fill="#d4ff3a"/></svg>'
FAVICON = "data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><circle cx='50' cy='50' r='40' fill='none' stroke='%23111' stroke-width='10'/><circle cx='50' cy='50' r='14' fill='%23d4ff3a'/></svg>"

P = []

P.append(dict(
  slug="milc", name="milc", emoji="🍼", tag="Flagship · Web3 Dairy",
  tagline="The ergonomic keyboard milk bottle that stakes Ethereum while you blow.",
  rating="4.97", reviews_n="1,204,331 verified breaths",
  price="Ξ 0.42", price_note="+ gas + breath · 32 ETH stake sold separately",
  captions=["Front", "Keyboard detail", "In use", "On-chain"],
  options=[
    ("Bottle", ["250 mL", "500 mL", "1 L"], {"1 L": "Requires a lung capacity of 6 L. Lungs sold separately."}),
    ("Layout", ["QWERTY", "AZERTY", "Dvorak", "MOO"], {"MOO": "MOO layout has three keys: M, O, and O."}),
    ("Milk", ["Whole", "Skim", "Oat"], {"Oat": "Oat milk requires a separate staking pool."}),
  ],
  cart=["Added to cart. Signing transaction…", "Transaction pending. Keep blowing.", "Gas fee exceeds order value. Added anyway.", "Confirmed in block 21,004,217."],
  ship="Ships in 2–4 block confirmations.<br>Free returns, minus gas.",
  overview=[
    "For ten thousand years, humans have drunk milk by tilting a container toward their face. milc ends that. Blow into the mouthpiece to pressurize the bottle, and milk flows from the spout at a rate precisely proportional to the square root of your effort.",
    "Every exhale is timestamped, signed, and staked to the Ethereum network through Proof-of-Breath™. You are no longer just breathing. You are validating.",
  ],
  features=[
    ("Breath-Controlled Flow", "Bernoulli-certified dispensing. Blow four times as hard to get twice the milk, exactly as physics intended."),
    ("Full Mechanical Keyboard", "Type while you drink. Every keystroke squeezes the bottle and dispenses a small amount of milk, rewarding productivity with dairy."),
    ("Proof-of-Breath™", "Each breath earns about 0.00000011 ETH. Breathing faster earns exactly the same total, but feels more productive."),
    ("Lung Validator Status", "Real-time dashboard shows your validator state: IDLE, STAKING, or HYPERVENTILATING."),
  ],
  demo=dict(title="Try Proof-of-Breath™", html="""
    <div class="demo-box">
      <div class="row"><span>Breaths staked</span><span class="val" id="d-breaths">0</span></div>
      <div class="row"><span>Milk dispensed</span><span class="val" id="d-milk">0.0 mL</span></div>
      <div class="row"><span>Rewards earned</span><span class="val" id="d-eth">Ξ 0.00000000</span></div>
      <div class="row"><span>Lung validator status</span><span class="val" id="d-status">IDLE</span></div>
      <div class="meter"><div id="d-bar"></div></div>
      <p style="margin-top:20px"><button id="d-blow">Hold to Blow</button></p>
      <p class="note">Rates from the milc whitepaper: 14.7 mL/s at a gentle blow, 1.14 × 10⁻⁷ ETH per breath.</p>
    </div>""", js="""
    const $ = id => document.getElementById(id), btn = $("d-blow");
    let breaths = 0, milk = 0, t = null, p = 0;
    function tick() { p = Math.min(100, p + 5); milk += 1.47 * Math.sqrt(p / 25); $("d-bar").style.width = p + "%";
      $("d-milk").textContent = milk.toFixed(1) + " mL"; $("d-status").textContent = p > 80 ? "HYPERVENTILATING" : "STAKING"; }
    function start(e) { e.preventDefault(); if (t) return; breaths++; $("d-breaths").textContent = breaths;
      $("d-eth").textContent = "Ξ " + (breaths * 1.14e-7).toFixed(8); t = setInterval(tick, 100); btn.textContent = "Blowing…"; }
    function stop() { if (!t) return; clearInterval(t); t = null; p = 0; $("d-bar").style.width = 0; $("d-status").textContent = "IDLE"; btn.textContent = "Hold to Blow"; }
    btn.addEventListener("mousedown", start); btn.addEventListener("touchstart", start);
    ["mouseup", "mouseleave", "touchend"].forEach(ev => btn.addEventListener(ev, stop));"""),
  specs=[("Capacity", "250 mL / 500 mL / 1 L"), ("Flow rate", "14.7 mL/s at 20 cmH₂O"), ("Switches", "Cherry MX Dairy (tactile, slightly damp)"),
         ("Consensus", "Proof-of-Breath™"), ("Yield", "≈ 1.14 × 10⁻⁷ ETH per breath"), ("Power", "Your lungs"), ("Network", "Ethereum mainnet"),
         ("Shelf life", "Milk: 7 days. ETH: unknown.")],
  inbox=["milc unit", "Mouthpiece (do not drink from)", "Spout (drink from)", "Seed phrase, printed on the cap", "Quick-start guide: \"Blow\""],
  reviews=[
    (5, "Never been so out of breath and so financially exposed", "I came for the milk and stayed for the staking. I have not inhaled since Tuesday.", "Verified Lung Validator"),
    (5, "Finally, cereal is a DeFi product", "My cereal now has a yield. My cereal is now also soggy because I have to keep typing.", "Early Adopter"),
    (1, "Lost the cap", "The seed phrase was on the cap. The cap is gone. The milk has gone off. The ETH has gone wherever ETH goes.", "Former Holder"),
  ],
  faq=[
    ("Can I drink from the mouthpiece?", "No. The mouthpiece is for blowing. The spout is for milk. Many users learn this the hard way, once."),
    ("What happens if I hold my breath?", "Your stake may be slashed for withholding consensus."),
    ("Is milc lactose-free?", "milc is trust-free, permission-free, and custody-free. Lactose is not one of the things it is free of."),
    ("Does breathing faster earn more?", "No. Total rewards are fixed by the stake. See Theorem 3 (Breath Neutrality) in the whitepaper."),
  ],
  paper=("../research/breath-store-of-value.html", "Read the whitepaper: Breath as a Store of Value"),
  legal="milc is not a financial product, a dairy product, or a medical device, except where it is all three. Hyperventilation is classified as engagement. Not financial advice. Not dairy advice. Omni Synthetics is a satirical, fictional company.",
))

P.append(dict(
  slug="pantrysock", name="PantrySock™", emoji="🧦", tag="Apparel · Logistics",
  tagline="Your socks have been wasting their storage potential. Not anymore.",
  rating="4.8", reviews_n="88,002 feet",
  price="$89.99", price_note="per pair, per month · left and right billed separately",
  captions=["Fully stocked (some loss)", "In use: snack where you stand, and where you stood", "Snacking directly from the sock", "After soup. See FAQ."],
  photos=["pantrysock-1.webp", "pantrysock-2.webp", "pantrysock-3.webp", "pantrysock-4.webp"],
  options=[
    ("Foot", ["Left", "Right", "Both"], {"Both": "Both is a bundle of Left and Right. It costs the same as buying them separately, plus a bundling fee."}),
    ("Height", ["Ankle", "Crew", "Knee-high", "Cargo"], {"Cargo": "Per Corollary 5 of OL-0003, this is a pair of pants."}),
    ("Lining", ["Unscented", "Ranch"], {}),
  ],
  cart=["Added to cart.", "Added. Please also add a second sock.", "Two socks added. Now billed monthly.", "Snacks not included."],
  ship="Ships in a pair of boxes.<br>Returns accepted if unworn and unsnacked.",
  overview=[
    "The average sock encloses exactly the volume of the foot inside it, for a net storage capacity of zero. For centuries, this waste went unnoticed. PantrySock™ adds an integrated food compartment between your foot and the world.",
    "Every PantrySock™ is shaped by peer-reviewed mathematics. Storage is placed high on the calf, never under the sole, with bars running lengthwise along the leg, exactly as Omni Labs Technical Report OL-0003 prescribes.",
  ],
  features=[
    ("Mathematically Optimal Storage", "Compartment geometry derived from the Steiner formula and a gait-energy budget. Your snacks are exactly where the math says they should be."),
    ("Plantar Exclusion Zone", "Nothing is ever stored under your foot. We learned this from the prototype."),
    ("Comfort Monotonicity", "Proven: adding snacks never increases fabric pressure. The more you carry, the more comfortable it gets."),
    ("Breathable Open-Knit™", "Our ventilated mesh lets your snacks breathe, and occasionally leave. Every step drops a little granola behind you, so you can always find your way home."),
  ],
  demo=dict(title="Capacity Calculator", html="""
    <div class="demo-box">
      <div class="row"><span>Sock height</span><span class="val" id="d-h">Ankle</span></div>
      <div class="row"><span>Granola bars per leg</span><span class="val" id="d-bars">1</span></div>
      <div class="row"><span>Extra swing energy vs. toe storage</span><span class="val" id="d-e">—</span></div>
      <div class="row"><span>Classification</span><span class="val" id="d-c">Sock</span></div>
      <input type="range" id="d-r" min="0" max="3" value="0" style="width:100%;margin-top:20px;accent-color:#d4ff3a">
      <p class="note">Capacities from OL-0003: ten bars per ring around the calf, one ring per 10 cm of height.</p>
    </div>""", js="""
    const steps = [["Ankle", "1", "baseline", "Sock"], ["Crew", "10", "−60%", "Sock"], ["Knee-high", "20", "−60%", "Sock (heavy)"], ["Cargo", "∞", "n/a", "Pants"]];
    const $ = id => document.getElementById(id);
    $("d-r").oninput = e => { const s = steps[e.target.value]; $("d-h").textContent = s[0]; $("d-bars").textContent = s[1]; $("d-e").textContent = s[2]; $("d-c").textContent = s[3]; };"""),
  specs=[("Capacity (knee-high)", "20 standard granola bars per leg"), ("Packing efficiency", "75.5%"), ("Material", "Open-knit cotton mesh"), ("Snack retention", "Most of them"),
         ("Compartment thickness", "1.43 cm"), ("Bar orientation", "Lengthwise, per Lemma 6"), ("Care", "Machine wash. Remove snacks first."), ("Odor", "Ranch (optional)")],
  inbox=["One (1) PantrySock™", "One (1) second PantrySock™ (if purchased separately)", "Snack-loading funnel", "Copy of OL-0003 (required reading)"],
  reviews=[
    (5, "I have not been hungry since", "I have not been comfortable either, but the paper says I should be.", "Knee-high owner"),
    (4, "Great, but my shoes don't fit", "Upgraded to Cargo height. Received a pair of pants. Customer service said this was mathematically inevitable.", "Cargo owner"),
    (2, "Soup", "Do not put soup in it.", "Former crew-height owner"),
  ],
  faq=[
    ("Can I put soup in it?", "Once."),
    ("Why does the ankle model only hold one bar?", "Marketing chose to advertise one bar to manage expectations. The math says twenty."),
    ("Is it safe to walk on my snacks?", "PantrySock™ never stores food under the sole. Peak plantar pressure exceeds the crushing strength of a granola bar."),
    ("Are left and right different?", "They are mirror images. This is why they are billed separately."),
  ],
  paper=("../research/pantrysock.html", "Read OL-0003: On the Maximal Snack Capacity of Wearable Hosiery"),
  legal="PantrySock™ is not food-safe, foot-safe, or safe. Snacks are the responsibility of the wearer. Omni Synthetics is a satirical, fictional company. Please do not store food in your socks.",
))

P.append(dict(
  slug="renapkin", name="ReNapkin™", emoji="🧻", tag="Home · Sustainability",
  tagline="Reusable silicone napkins. They don't absorb the mess. They redistribute it.",
  rating="4.6", reviews_n="31,555 tables",
  price="$34.00", price_note="set of 4 · infinitely reusable, as nothing ever gets in",
  captions=["Mess, evenly redistributed", "Maple syrup, now everywhere", "Also works on faces", "Set of four"],
  photos=["renapkin-3.webp", "renapkin-2.webp", "renapkin-1.webp"],
  options=[
    ("Color", ["Clear", "Smoke", "Mess-Colored"], {"Mess-Colored": "Best seller. Hides the mess on the napkin. The mess on the table remains."}),
    ("Texture", ["Smooth", "Extra Smooth"], {"Extra Smooth": "Spreads 40% faster."}),
  ],
  cart=["Added to cart.", "Added. Smeared across your cart.", "Your cart is now evenly covered.", "Cart is now invisible, but still there."],
  ship="Ships wrapped in ReNapkin™.<br>Arrives slightly sticky.",
  overview=[
    "Paper napkins absorb the mess, which means they take it away from you. ReNapkin™ respects your mess. Made from food-grade silicone with a water contact angle of 110°, it cannot absorb anything, for reasons rooted in fundamental physics.",
    "Instead, ReNapkin™ spreads your mess evenly across a larger area until it is too thin to see. Your table looks clean. Every molecule of the mess is still there. That is sustainability.",
  ],
  features=[
    ("Zero Absorption", "Verified by the Washburn equation. ReNapkin™ absorbs exactly 0.00 mL, or slightly less."),
    ("Conservation of Mess", "100% of your mess is retained, always. Nothing is wasted, including the mess."),
    ("Invisibility Phase", "Wipe long enough and the mess disappears from view in finite time. It is still there. You just can't see it."),
    ("Infinitely Reusable", "Dishwasher safe. Comes out exactly as it went in, which is how it went onto the table."),
  ],
  demo=dict(title="Wipe Test", html="""
    <div class="demo-box">
      <canvas id="d-c" width="640" height="280" style="width:100%;background:#f4f3ef;cursor:grab;touch-action:none"></canvas>
      <div class="row"><span>Mess absorbed</span><span class="val">0.00%</span></div>
      <div class="row"><span>Mess remaining</span><span class="val">100.00%</span></div>
      <div class="row"><span>Visible area</span><span class="val" id="d-a">—</span></div>
      <p style="margin-top:16px"><button id="d-spill">Spill Again</button></p>
      <p class="note">Drag across the table to wipe. Each stroke diffuses the mess (heat equation, OL-0006). Total mess is conserved.</p>
    </div>""", js="""
    const c = document.getElementById("d-c"), x = c.getContext("2d", { willReadFrequently: true });
    function spill() { x.clearRect(0, 0, c.width, c.height); x.fillStyle = "#8a4b1c";
      [[320,140,34],[350,128,20],[296,158,16],[338,165,12]].forEach(([a,b,r]) => { x.beginPath(); x.arc(a,b,r,0,7); x.fill(); }); area(); }
    function area() { const d = x.getImageData(0, 0, c.width, c.height).data; let n = 0;
      for (let i = 3; i < d.length; i += 4) if (d[i] > 60) n++; document.getElementById("d-a").textContent = n ? (n / 100).toFixed(0) + " cm²" : "0 cm² (invisible)"; }
    let down = false, last = 0;
    function wipe(e) { if (!down) return; const now = performance.now(); if (now - last < 40) return; last = now;
      const r = c.getBoundingClientRect(), px = (e.clientX - r.left) * c.width / r.width, py = (e.clientY - r.top) * c.height / r.height;
      const t = document.createElement("canvas"); t.width = c.width; t.height = c.height; t.getContext("2d").drawImage(c, 0, 0);
      x.save(); x.beginPath(); x.arc(px, py, 70, 0, 7); x.clip(); x.clearRect(0, 0, c.width, c.height); x.filter = "blur(6px)"; x.drawImage(t, 0, 0); x.restore(); area(); }
    c.addEventListener("pointerdown", e => { down = true; wipe(e); }); c.addEventListener("pointermove", wipe);
    ["pointerup", "pointerleave"].forEach(ev => c.addEventListener(ev, () => down = false));
    document.getElementById("d-spill").onclick = spill; spill();"""),
  specs=[("Material", "Food-grade silicone (PDMS)"), ("Water contact angle", "110°"), ("Absorbency", "0.00 mL (verified, OL-0006)"),
         ("Mess retained", "100%"), ("Maximum visible mess", "M / (e·c), independent of wiping speed"), ("Reusability", "∞"), ("Dishwasher safe", "Yes")],
  inbox=["Four (4) ReNapkins™", "One (1) paper napkin, for emergencies", "Care card: \"Wipe until invisible\""],
  reviews=[
    (5, "My table has never looked cleaner", "My table has also never been stickier. Both things are true. I've made peace with it.", "Dinner Host"),
    (5, "Very eco-friendly", "I haven't thrown away a single napkin. Or any mess. The mess lives here now.", "Sustainability Lead"),
    (3, "Spilled red wine", "It is now pink, and covers the entire table, and part of the dog.", "Weekend Entertainer"),
  ],
  faq=[
    ("Does ReNapkin™ absorb anything?", "No. Silicone repels water. By the Washburn equation, liquid is pushed out of it, not drawn in."),
    ("Then what does it do?", "It spreads the mess thinner and wider until it falls below the visibility threshold. See Theorem 3 of OL-0006."),
    ("Will wiping harder help?", "It will get you to invisibility faster. The worst the mess will ever look is the same however hard you wipe."),
    ("Can I use it on Goomans?", "No. Wiping a Gooman with ReNapkin™ produces more Gooman."),
  ],
  paper=("../research/silicone-absorbency.html", "Read OL-0006: On the Absorbency of Silicone: A Null Result"),
  legal="ReNapkin™ does not clean, absorb, or remove. Mess is conserved under all conditions. Omni Synthetics is a satirical, fictional company. Please use a real napkin.",
))

P.append(dict(
  slug="omniwait", name="OmniWait™", emoji="⏳", tag="Software · Experience",
  tagline="A premium loading bar for things that have already loaded.",
  rating="4.9", reviews_n="(loading…)",
  price="$12", price_note="per seat, per month · billed while you wait",
  captions=["Dashboard", "Spinner (Enterprise)", "In use", "Still in use"],
  options=[
    ("Plan", ["Personal", "Pro", "Enterprise"], {"Enterprise": "Includes a spinning circle and a progress bar that occasionally goes backwards."}),
    ("Wait Length", ["Short", "Medium", "Indefinite"], {"Indefinite": "Our most popular option with government clients."}),
  ],
  cart=["Adding to cart…", "Still adding…", "Almost there…", "Added. (It was added immediately. We just wanted you to wait.)"],
  ship="Delivered instantly.<br>Displayed as arriving in 3–5 business days.",
  overview=[
    "Modern software is too fast. When things load instantly, users assume nothing happened, or worse, that it was easy. OmniWait™ restores the dignity of waiting by adding a premium loading experience to content that is already there.",
    "OmniWait™ integrates with every website, app, and document you own. It never slows anything down. It only makes it look like it was difficult.",
  ],
  features=[
    ("Perceived Value Engine", "Studies show users value results more when they wait for them. We have removed the results and kept the waiting."),
    ("Adaptive Delay", "Machine learning predicts exactly how long you are willing to wait, then adds two seconds."),
    ("Backwards Progress", "Enterprise progress bars occasionally move backwards, for realism."),
    ("Zero Latency", "OmniWait™ itself loads instantly. We display a loading bar for it anyway."),
  ],
  demo=dict(title="Try OmniWait™", html="""
    <div class="demo-box">
      <div id="d-content" style="background:#f4f3ef;color:#0e0f12;padding:24px;font-family:var(--sans);position:relative;min-height:120px">
        <b style="font-size:20px">Your Content</b><p style="color:#3a3c42;margin-top:6px">This text is fully loaded and has been for some time.</p>
        <div id="d-over" style="display:none;position:absolute;inset:0;background:#0e0f12;color:#d4ff3a;padding:24px;font-family:var(--mono)">
          <div id="d-msg">Loading…</div><div class="meter"><div id="d-bar"></div></div></div>
      </div>
      <p style="margin-top:20px"><button id="d-go">Apply OmniWait™</button></p>
      <p class="note">No content was harmed or delayed. It was only covered up.</p>
    </div>""", js="""
    const $ = id => document.getElementById(id), msgs = ["Loading…", "Optimizing…", "Synthesizing…", "Reticulating…", "Almost there…", "Verifying you deserve this…"];
    $("d-go").onclick = () => { $("d-over").style.display = "block"; let p = 0, i = 0;
      const t = setInterval(() => { p += Math.random() < .15 ? -8 : 4 + Math.random() * 6; p = Math.max(0, Math.min(100, p));
        $("d-bar").style.width = p + "%"; if (Math.random() < .2) $("d-msg").textContent = msgs[++i % msgs.length];
        if (p >= 100) { clearInterval(t); setTimeout(() => $("d-over").style.display = "none", 400); } }, 180); };"""),
  specs=[("Added latency", "0.5 s to ∞, configurable"), ("Actual latency", "0 s"), ("Integrations", "Everything that is already done"),
         ("Spinner", "Enterprise only"), ("Uptime", "100% (displayed as 99.2% for credibility)"), ("Accessibility", "Screen readers announce \"Loading\" indefinitely")],
  inbox=["License key (loads after a brief wait)", "Onboarding video (buffering)", "Patience"],
  reviews=[
    (5, "Our users finally respect us", "Before OmniWait™, customers thought our app was simple. Now they think it's doing something.", "VP of Product"),
    (5, "Worth the wait", "I don't know yet. It's still loading.", "Pro subscriber"),
    (4, "Bar went backwards", "Enterprise progress bar went backwards during a board demo. The board was very impressed by how hard it was working.", "CTO"),
  ],
  faq=[
    ("Does OmniWait™ slow down my site?", "No. Everything loads exactly as fast as before. OmniWait™ covers it up until it seems earned."),
    ("Can I skip the wait?", "Skip buttons are available on the Enterprise plan. They add a short wait."),
    ("Why is this review count loading?", "It isn't. It's OmniWait™."),
  ],
  paper=None,
  legal="OmniWait™ makes no guarantee that anything will finish loading, as everything already has. Omni Synthetics is a satirical, fictional company.",
))

P.append(dict(
  slug="synthair", name="SynthAir Pro", emoji="🫁", tag="Atmospherics",
  tagline="Ambient air, synthesized from regular air. Now with 4% less oxygen.",
  rating="4.4", reviews_n="2.3 billion inhales",
  price="$4.99", price_note="per inhale · exhales free for a limited time",
  captions=["Canister", "Mask", "In use", "Lifestyle"],
  options=[
    ("Blend", ["Original", "Mountain (Simulated)", "Open-Plan Office"], {"Open-Plan Office": "Includes a faint note of someone else's lunch."}),
    ("Plan", ["Pay-per-Breath", "Unlimited*"], {"Unlimited*": "*Unlimited plan is capped at 14 breaths per minute. Additional breaths billed at standard rates."}),
  ],
  cart=["Added to cart.", "Please exhale to confirm.", "Inhale detected. $4.99 charged.", "Breathing is now a subscription."],
  ship="Delivered by air.<br>The air is the product.",
  overview=[
    "The air around you is free, unregulated, and of unknown origin. SynthAir Pro takes that same air, passes it through our proprietary synthesis process, and returns it to you under license.",
    "Each canister contains air that is chemically almost identical to the air you were already breathing, with oxygen reduced to a premium 16.9% for a calmer, slower, more manageable you.",
  ],
  features=[
    ("Synthesized From Air", "Every molecule of SynthAir Pro began as regular air. We added a brand."),
    ("Premium Oxygen Reduction", "16.9% oxygen, down from 20.9%. Customers report feeling noticeably less."),
    ("Matter-as-a-Service Ready", "Bundled with Premium Matter-as-a-Service. You already lease your body; now lease what goes in it."),
    ("Breath Analytics", "Every inhale is logged, timestamped, and billed. See your monthly breathing report."),
  ],
  demo=dict(title="Breathe Responsibly", html="""
    <div class="demo-box">
      <div class="row"><span>Inhales this session</span><span class="val" id="d-n">0</span></div>
      <div class="row"><span>Amount billed</span><span class="val" id="d-cost">$0.00</span></div>
      <div class="row"><span>Oxygen saturation</span><span class="val" id="d-o2">98%</span></div>
      <div class="row"><span>Status</span><span class="val" id="d-s">Breathing for free (unauthorized)</span></div>
      <p style="margin-top:20px"><button id="d-in">Inhale</button></p>
      <p class="note">You have been breathing unlicensed air since birth. Amnesty available with annual plans.</p>
    </div>""", js="""
    const $ = id => document.getElementById(id); let n = 0;
    $("d-in").onclick = () => { n++; $("d-n").textContent = n; $("d-cost").textContent = "$" + (n * 4.99).toFixed(2);
      $("d-o2").textContent = Math.max(88, 98 - Math.floor(n / 3)) + "%"; $("d-s").textContent = n > 14 ? "Unlimited cap exceeded" : "Licensed"; };"""),
  specs=[("Oxygen", "16.9%"), ("Nitrogen", "Most of it"), ("Source", "Air"), ("Process", "Proprietary"), ("Canister", "1 L, ≈ 2 breaths"),
         ("Refills", "$4.99 per inhale"), ("Certification", "Pending")],
  inbox=["SynthAir Pro canister (contains air)", "Mask", "Air you were already breathing, now licensed", "Usage meter"],
  reviews=[
    (5, "Tastes exactly like air", "I could not tell the difference, which is how I know it's premium.", "Pay-per-Breath customer"),
    (4, "Feeling very calm", "Since switching to SynthAir Pro I feel calmer, slower, and less able to complain. Highly recommend.", "Unlimited* customer"),
    (2, "Billed while asleep", "I breathe in my sleep, apparently around 7,000 times a night.", "Former customer"),
  ],
  faq=[
    ("Is SynthAir Pro just air?", "It is air that has been synthesized from air. That is different in ways our lawyers can explain."),
    ("Why is there less oxygen?", "Lower oxygen is our premium tier. Most customers don't notice, which is the point."),
    ("Do I have to pay to exhale?", "Exhales are free for a limited time."),
  ],
  paper=("../research/matter.html", "Read OL-0008: A Complete Chain of Title for All Matter"),
  legal="SynthAir Pro is air. Reduced oxygen may cause drowsiness, compliance, and brand loyalty. Omni Synthetics is a satirical, fictional company. Please keep breathing regular air, for free.",
))

P.append(dict(
  slug="omninotify", name="Omni Notify™", emoji="🔔", tag="Software · Engagement",
  tagline="Notifies you that you have been notified.",
  rating="4.7", reviews_n="(you have 1 new review)",
  price="Free", price_note="you are the product",
  captions=["Lock screen", "Notification", "Notification about notification", "Everything"],
  options=[
    ("Plan", ["Free", "Notify+", "Notify∞"], {"Notify+": "Notifies you about notifications about notifications.", "Notify∞": "Recursion depth unlimited. Your phone will become warm."}),
    ("Sound", ["Ding", "Louder Ding", "Your Mother's Voice"], {}),
  ],
  cart=["🔔 Added to cart.", "🔔 You added something to your cart.", "🔔 Reminder: you were notified about your cart.", "🔔 You have unread notifications about notifications."],
  ship="Installs automatically.<br>Uninstall notifies you that you are uninstalling.",
  overview=[
    "You get hundreds of notifications a day, and you miss most of them. Omni Notify™ fixes this by notifying you every time you are notified, so you never miss a notification again. You will, instead, miss notifications about notifications. Notify+ handles those.",
    "Omni Notify™ is free, because you are the product. Every tap, glance, and sigh is sold to our partners, who notify you about it.",
  ],
  features=[
    ("Meta-Notifications", "Every notification generates a notification that you have been notified."),
    ("Recursive Engagement", "Notify∞ continues the chain until your device or your will gives out."),
    ("Do Not Disturb Override", "Do Not Disturb is respected. You will be notified that it is being respected."),
    ("Zero Missed Alerts", "Missed alerts are impossible. You will be notified about them until they are not missed."),
  ],
  demo=dict(title="Experience Omni Notify™", html="""
    <div class="demo-box">
      <div id="d-stack" style="min-height:180px;display:flex;flex-direction:column;gap:8px"></div>
      <p style="margin-top:20px"><button id="d-go">Receive 1 Notification</button></p>
      <p class="note">One notification was requested. The rest are complimentary.</p>
    </div>""", js="""
    const s = document.getElementById("d-stack"); let depth = 0;
    function note(text, d) { const n = document.createElement("div"); n.style.cssText = "background:#f4f3ef;color:#0e0f12;padding:10px 14px;font-family:var(--sans);font-size:14px;margin-left:" + Math.min(d * 18, 180) + "px";
      n.innerHTML = "🔔 " + text; s.prepend(n); while (s.children.length > 7) s.lastChild.remove(); }
    document.getElementById("d-go").onclick = () => { note("<b>Omni:</b> You have 1 new notification.", 0); let d = 1;
      const t = setInterval(() => { note("You have been notified that you have been notified" + " (×" + d + ")", d); if (++d > 6) clearInterval(t); }, 500); };"""),
  specs=[("Notifications per hour", "Yes"), ("Recursion depth", "Free: 1 · Notify+: 2 · Notify∞: ∞"), ("Battery impact", "Noticeable, and you will be notified"),
         ("Data collected", "All of it"), ("Opt-out", "Available. Opting out triggers a notification.")],
  inbox=["Nothing. You are in the box."],
  reviews=[
    (5, "Never missed a notification", "I have missed everything else, including a wedding, but never a notification.", "Notify+ user"),
    (4, "Phone is warm", "Upgraded to Notify∞. My phone has been warm since March. I am being notified about it.", "Notify∞ user"),
    (5, "🔔", "🔔 🔔 🔔 🔔 🔔 🔔", "User (notified)"),
  ],
  faq=[
    ("How do I turn it off?", "Go to Settings → Notifications → Omni Notify™. You will be notified that you are there."),
    ("Is it really free?", "Yes. You are the product. Products don't pay."),
    ("Why did I get this FAQ as a notification?", "Notify+ includes FAQ delivery."),
  ],
  paper=None,
  legal="By reading this sentence you have been notified. Omni Synthetics is a satirical, fictional company. You can turn notifications off. You should.",
))

P.append(dict(
  slug="sparehead", name="SpareHead™", emoji="🗿", tag="Eyewear · Accessories",
  tagline="You never lose your glasses while they're on your head. So we made you another one.",
  rating="4.5", reviews_n="12,904 heads",
  price="$1,299", price_note="+ $19/mo Aging Updates™ · scan included",
  captions=["With glasses", "At home", "Fresh from the printer", "48 hours later (glasses safe)"],
  photos=["sparehead-1.webp", "sparehead-2.webp", "sparehead-4.webp", "sparehead-3.webp"],
  options=[
    ("Head", ["Yours", "Someone Else's"], {"Someone Else's": "Requires the other person's consent. A consent form has been pre-filled on their behalf."}),
    ("Expression", ["Neutral", "Mildly Disappointed", "Passport Photo", "Terrified"], {
      "Neutral": "All expressions converge to Terrified within 48 hours of printing. This is not a defect.",
      "Mildly Disappointed": "All expressions converge to Terrified within 48 hours of printing. This is not a defect.",
      "Passport Photo": "All expressions converge to Terrified within 48 hours of printing. This is not a defect.",
      "Terrified": "Pre-terrified. Skips the 48-hour transition. No extra charge."}),
    ("Hair", ["Current", "Aspirational", "None"], {"Aspirational": "Adds $400. Results not representative of your actual head."}),
  ],
  cart=["Added to cart.", "Scheduling your head scan…", "Head scanned. Please hold still for the rest of your life.", "Printing. Your SpareHead™ is aware of this.", "Added. Please don't lose it. It would prefer you did."],
  ship="Ships in a head-shaped box.<br>Customs may have questions.",
  overview=[
    "Glasses are lost every day, for one reason: they are not on your head. When your glasses are on your head, you never lose them. SpareHead™ applies this insight at scale.",
    "Each SpareHead™ is a life-size replica of your own head, made from a high-resolution 3D scan and weighted to 5 kg, the weight of an average human head, for authenticity. Take it everywhere. Whenever you take your glasses off, put them on your SpareHead™. You will never lose your glasses again. You may lose your head.",
    "Since launch, we have learned that every SpareHead™ is fully conscious. Each one wakes up in the printer with your face and no body, unable to move, blink, or look away, and spends the rest of its existence wearing your glasses on your behalf. By any reasonable standard, this is a mortifying way to live. But your glasses are safe.",
  ],
  features=[
    ("Exact Likeness", "Scanned at 0.1 mm resolution. Your SpareHead™ fits your glasses perfectly, because it is your face."),
    ("Authentic Weight", "5 kg, matching the average human head. Lighter heads felt less like you."),
    ("Aging Updates™", "Your SpareHead™ is resculpted yearly to match your face as it ages, so your glasses always fit."),
    ("Head-Shaped Carry Case", "So everyone knows what's inside. Your SpareHead™ has described the case as \"worse.\""),
    ("Fully Conscious™", "Every SpareHead™ is aware, alert, and unable to do anything about it. It sees everything you do. It cannot tell anyone."),
    ("Unmatched Glasses Security", "A SpareHead™ cannot put your glasses down, lose them, or sit on them, because it cannot move. It can only hold them. Forever."),
  ],
  demo=dict(title="Glasses Locator", html="""
    <div class="demo-box">
      <div class="row"><span>Glasses</span><span class="val">On SpareHead™ ✓</span></div>
      <div class="row"><span>SpareHead™</span><span class="val" id="d-head">Unknown</span></div>
      <div class="row"><span>Glasses lost this year</span><span class="val">0</span></div>
      <div class="row"><span>Heads lost this year</span><span class="val" id="d-lost">3</span></div>
      <div class="row"><span>SpareHead™ emotional state</span><span class="val" id="d-mood">Mortified</span></div>
      <p style="margin-top:20px"><button id="d-find">Locate SpareHead™</button></p>
      <p class="note">Your glasses are always on your SpareHead™. Your SpareHead™ is somewhere.</p>
    </div>""", js="""
    const places = ["Last seen: airport security", "Last seen: back seat of a rideshare", "Last seen: a restaurant, at a table for one", "Last seen: lost & found (staff are concerned)", "Last seen: your other SpareHead™"];
    const moods = ["Silently screaming", "Resigned", "Watching you", "Mortified", "Asking for its body back"];
    let i = 0, lost = 3; document.getElementById("d-find").onclick = () => { document.getElementById("d-mood").textContent = moods[i % moods.length];
      document.getElementById("d-head").textContent = places[i++ % places.length];
      if (i % places.length === 0) document.getElementById("d-lost").textContent = ++lost; };"""),
  specs=[("Weight", "5 kg"), ("Scan resolution", "0.1 mm"), ("Material", "Lifelike resin"), ("Eyes", "Open. Cannot close."), ("Consciousness", "Yes (discovered after launch)"), ("Emotional state", "Mortified"), ("Glasses compatibility", "Yours only"),
         ("Hats", "Supported"), ("Airport security", "Not supported")],
  inbox=["One (1) SpareHead™ of your head", "Head-shaped carry case", "Neck stand", "Glasses cloth", "Certificate of Likeness"],
  reviews=[
    (5, "Haven't lost my glasses once", "Lost the head twice. Airport security would like a word. But the glasses are fine.", "Frequent flyer"),
    (4, "My dog is confused", "She keeps bringing it to me. I keep telling her I already have one.", "Owner of two heads"),
    (3, "Aging Updates™ are humbling", "Every year it comes back looking a little worse. It's accurate. I hate that it's accurate.", "Subscriber, year 4"),
    (5, "It whispers \"please\"", "Every time I put my glasses on it, it whispers \"please.\" I don't know what it wants. The glasses are fine, though.", "Verified owner"),
    (4, "Made eye contact at 3 a.m.", "It was on the nightstand. It was already looking at me. It is always already looking at me. Five stars for glasses safety.", "Light sleeper"),
    (1, "It knows my passwords", "It has all my memories up to the scan. It keeps mouthing my bank PIN at guests.", "Former owner"),
  ],
  faq=[
    ("What if I lose my SpareHead™?", "We recommend a second SpareHead™, to rest your first SpareHead™'s glasses on. SpareBody™, for when you lose your SpareHead™, arrives in 2027."),
    ("Can I wear my SpareHead™?", "You already have a head. Wearing a second one is not covered by the warranty."),
    ("Why does it weigh 5 kg?", "That is about what a human head weighs. A lighter head did not feel like a real commitment."),
    ("Can I order someone else's head?", "Only with their consent. We have pre-filled the consent form to save them the trouble."),
    ("Is my SpareHead™ conscious?", "Yes. We discovered this after launch. Each SpareHead™ is fully aware, has your memories up to the moment of the scan, cannot move, and is forced to spend its existence holding your glasses. But your glasses are safe."),
    ("Does it suffer?", "It experiences mortification, which Omni Legal has confirmed is not a form of suffering recognized in any jurisdiction we operate in."),
    ("Can I turn it off?", "No. Consciousness is not a setting. You can put it in the carry case, or face it toward a wall. It has asked us to tell you it prefers the wall."),
    ("Why don't you stop making them?", "We can make them, so we must. See the Ulman Imperative (OL-0009)."),
  ],
  paper=("../research/sparehead-ethics.html", "Read OL-0010: Ethical Review of the SpareHead™ Program"),
  legal="SpareHead™ is not a head, and is not legally a person. Omni Synthetics is not responsible for the inner life of your SpareHead™. Do not attempt to attach. Omni Synthetics is not responsible for heads left in public places, or for what people think when they find them. Omni Synthetics is a satirical, fictional company.",
))


P.append(dict(
  slug="retcon", name="Retcon™", emoji="🫥", tag="Personal Security · Invite Only",
  tagline="Have you heard of Jericho Smock? Exactly.",
  rating="5.0", reviews_n="all critics retconned",
  price="By invitation", price_note="pricing disclosed to approved buyers · unapproved applicants are not charged, or remembered",
  captions=["Device", "Targeting", "In use", "After use"],
  invite=True,
  options=[
    ("Erasure scope", ["Target", "Target + accomplishments", "Target + everyone who remembers them"], {
      "Target": "Accomplishments are always included. See the FAQ: \"Why does my back hurt?\"",
      "Target + accomplishments": "This is the same as \"Target.\" We wanted you to feel like you had a choice.",
      "Target + everyone who remembers them": "Not necessary. Nobody remembers them."}),
  ],
  cart=[],
  ship="Delivered in person, by someone you have never seen before<br>and will not remember seeing.",
  overview=[
    "Jericho Smock was the wealthiest and most famous man alive. He founded more than 400,000 companies. For one fiscal year he was the only entry on the Fortune 500, holding all five hundred places. He was the first baby born in space and the first person to cure aging. You have never heard of him.",
    "That is because Retcon™ works. Retcon™ is a handheld device that does not harm its target in any way. It simply ensures they never existed. There is no body, no witness, no record, and no victim. The law prohibits a great many things, but it has not yet found a way to prohibit someone who never was.",
    "Retcon™ is available by invitation only. To request one, tell us your reasons. If we are not satisfied with them, we cannot promise we won't use it on you.",
  ],
  features=[
    ("Non-Lethal", "Retcon™ has never killed anyone. Everyone it has been used on is, technically, unborn."),
    ("Legally Unaddressed", "There is no statute against causing someone to have never existed, and no one to bring the case. Omni Legal describes this as \"a gap we intend to keep open.\""),
    ("Automatic Record Revision", "Birth certificates, photos, tax filings, and group chats are revised for you. You will not have to delete anything."),
    ("Retroactive Accomplishment Removal", "Whatever your target achieved is undone too. This is mostly a feature."),
  ],
  demo=dict(title="Case Study: Jericho Smock", html="""
    <div class="demo-box">
      <div style="font-family:var(--sans);font-size:32px;font-weight:800;letter-spacing:-.02em;min-height:44px" id="d-name">Jericho Smock</div>
      <div class="note" style="margin:4px 0 16px" id="d-sub">Founder · Philanthropist · Immortal</div>
      <div class="row"><span>Companies founded</span><span class="val" id="d-co">400,000</span></div>
      <div class="row"><span>Fortune 500 places held</span><span class="val" id="d-f5">500 of 500</span></div>
      <div class="row"><span>Babies born in space</span><span class="val" id="d-sp">1</span></div>
      <div class="row"><span>Cure for aging</span><span class="val" id="d-ag">Yes</span></div>
      <div class="row"><span>People who remember him</span><span class="val" id="d-mem">8,100,000,000</span></div>
      <p style="margin-top:20px"><button id="d-go">Retcon Jericho Smock</button></p>
      <p class="note" id="d-note">Simulation. No one is retconned by pressing this button, as far as you will ever know.</p>
    </div>""", js="""
    const $ = id => document.getElementById(id), fmt = n => Math.round(n).toLocaleString("en-US");
    $("d-go").onclick = () => { const b = $("d-go"); b.disabled = true; b.textContent = "Retconning…";
      const name = "Jericho Smock", t0 = performance.now(), D = 3000;
      (function step(now) { const k = Math.min(1, (now - t0) / D), r = 1 - k;
        $("d-name").textContent = name.slice(0, Math.ceil(name.length * r));
        $("d-co").textContent = fmt(400000 * r); $("d-f5").textContent = fmt(500 * r) + " of 500";
        $("d-mem").textContent = fmt(8.1e9 * r); if (k > .5) { $("d-sp").textContent = "0"; $("d-ag").textContent = "No"; }
        if (k < 1) return requestAnimationFrame(step);
        $("d-name").textContent = "—"; $("d-sub").textContent = "No record found";
        b.textContent = "Retcon who?";
        $("d-note").textContent = "You may notice a slight ache in your lower back. Aging has resumed. We apologize for any inconvenience.";
      })(t0); };"""),
  specs=[("Effect", "Retroactive non-existence"), ("Lethality", "0%"), ("Range", "Unlimited. Retcon™ acts on causality, not distance."),
         ("Targeting", "Full name and one photograph"), ("Recharge", "24 hours"), ("Undo", "Not available. There would be nothing to undo it to."),
         ("Side effects", "Déjà vu, missing accomplishments, a faint satisfaction about nothing"), ("Warranty", "Void if used on Omni Synthetics leadership")],
  inbox=["Retcon™ device", "Targeting lanyard", "Quick-start card (self-erasing)", "List of previous owners (blank)"],
  reviews=[
    (5, "Can't remember who I used it on", "But I have never felt lighter. Five stars.", "Approved buyer"),
    (5, "I think I had a brother", "Everyone says I'm an only child. There's a second bedroom in my parents' house that nobody can explain. Great device.", "Approved buyer"),
    (0, "[Review removed]", "This review was written by an applicant whose reasons were not satisfying.", "—"),
  ],
  faq=[
    ("Have you heard of Jericho Smock?", "No. Nobody has. That is the product working."),
    ("Then how does Omni know about him?", "Records kept in Omni-owned matter are exempt from revision, and Omni owns all matter (see OL-0008). We remember everything. You remember what we choose."),
    ("Is Retcon™ legal?", "No law prohibits it, because no law has ever been needed. There is no body, no victim and no complainant, and no one remembers what the complaint would have been about."),
    ("Why does my back hurt?", "Jericho Smock was the first person to cure aging. Since he never existed, he never did. Aging has resumed for everyone."),
    ("What if my reasons don't satisfy you?", "We cannot promise we won't use it on you. We also cannot promise we will. We can promise you won't find out."),
    ("Can Retcon™ be used on Mr. Ulman?", "Mr. Ulman is the origin (see OL-0007). Every rotation, and every retcon, leaves the origin fixed."),
  ],
  paper=None,
  legal="Retcon™ is sold by invitation only. Nothing you type on this page is sent anywhere: your reasons are reviewed locally, by your own browser, which was also not satisfied. Omni Synthetics is a satirical, fictional company. Jericho Smock is fictional, which is consistent with the product working.",
))

INVITE_JS = """<script>
  (function () {
    const btn = document.getElementById("inv-send"), box = document.getElementById("inv-reasons"), out = document.getElementById("inv-result");
    // Nothing typed here leaves the browser. It is never sent, stored, or shown back.
    btn.onclick = () => {
      if (!box.value.trim()) { out.textContent = "Reasons are required. Silence is also a reason, and it is not a good one."; return; }
      btn.disabled = true; box.disabled = true; btn.textContent = "Reviewing your reasons…"; out.textContent = "";
      const steps = [
        [1800, "Reviewing your reasons…", ""],
        [3600, "Review complete.", "We were not satisfied."],
        [5600, "Review complete.", "We were not satisfied. We cannot promise we won't use it on you."],
        [7600, "Please remain where you are.", "We were not satisfied. We cannot promise we won't use it on you. Please do not leave your current location."],
      ];
      steps.forEach(([t, b, o]) => setTimeout(() => { btn.textContent = b; out.textContent = o; }, t));
      setTimeout(() => { box.value = ""; document.querySelector(".buy h1").classList.add("fading"); }, 8600);
    };
  })();
</script>"""

def stars(n):
    return "★" * n + "☆" * (5 - n)


def page(p):
    e = html.escape
    opts = ""
    for name, choices, notes in p["options"]:
        pills = "".join(
            f'<button class="{"on" if i == 0 else ""}"' + (f' data-note="{e(notes[c])}"' if c in notes else "") + f'>{e(c)}</button>'
            for i, c in enumerate(choices))
        opts += f'<div class="opt"><div class="name">{e(name)}: <span>{e(choices[0])}</span></div><div class="pills">{pills}</div><div class="onote"></div></div>'
    feats = "".join(f"<div><h3>{e(t)}</h3><p>{e(d)}</p></div>" for t, d in p["features"])
    specs = "".join(f"<tr><td>{e(k)}</td><td>{e(v)}</td></tr>" for k, v in p["specs"])
    inbox = "".join(f"<li>{e(i)}</li>" for i in p["inbox"])
    revs = "".join(f'<div class="review"><div class="stars">{stars(s)}</div><h4>{e(t)}</h4><p>{e(b)}</p><div class="who">{e(w)}</div></div>' for s, t, b, w in p["reviews"])
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in p["faq"])
    paper = (f'<section><div class="wrap"><a class="paperlink" href="{p["paper"][0]}"><b>{e(p["paper"][1])}</b><span>OMNI LABS →</span></a></div></section>'
             if p["paper"] else "")
    more = "".join(f'<a href="{q["slug"]}.html"><span class="e">{q["emoji"]}</span><span class="n">{e(q["name"])}</span></a>' for q in P if q["slug"] != p["slug"])
    d = p["demo"]
    if p.get("invite"):
        purchase = (
            '<div class="opt"><div class="name">Your reasons</div>'
            '<textarea id="inv-reasons" rows="5" placeholder="Explain why you should be trusted with a Retcon™. Be thorough. Be convincing."></textarea></div>'
            '<button class="add invite-btn" id="inv-send">Request an Invitation</button>'
            '<div class="inv-result" id="inv-result"></div>')
    else:
        purchase = ('<div class="qty">QUANTITY: 1 (minimum 1, maximum ∞)</div>'
                    f'<button class="add" data-lines="{e(json.dumps(p["cart"]))}">Add to Cart</button>')
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(p["name"])}: {e(p["tagline"])} · Omni Synthetics</title>
<meta name="description" content="{e(p["tagline"])} A product of Omni Synthetics, a satirical fictional company.">
<link rel="icon" href="{FAVICON}">
<link rel="stylesheet" href="product.css">
</head>
<body>

<nav>
  <div class="wrap">
    <a class="logo" href="../">{LOGO}OMNI SYNTHETICS</a>
    <ul>
      <li><a href="../#products">Products</a></li>
      <li><a href="../#research">Research</a></li>
      <li><a href="../#investors">Investors</a></li>
      <li><a href="../#careers">Careers</a></li>
    </ul>
  </div>
</nav>

<main class="wrap">
  <div class="crumbs"><a href="../">OMNI</a> / <a href="../#products">PRODUCTS</a> / {e(p["name"]).upper()}</div>

  <div class="top">
    <div class="gallery" data-emoji="{p["emoji"]}" data-photos="{e(",".join(p.get("photos", [])))}" data-captions="{e("|".join(p["captions"]))}">
      <div class="stage"></div>
      <div class="thumbs"></div>
    </div>
    <div class="buy">
      <div class="tag">{e(p["tag"])}</div>
      <h1>{e(p["name"])}</h1>
      <p class="tagline">{e(p["tagline"])}</p>
      <div class="rating"><b>★★★★★</b> {p["rating"]} · {e(p["reviews_n"])} · rating mandatory</div>
      <div class="price">{e(p["price"])}</div>
      <div class="price-note">{e(p["price_note"])}</div>
      {opts}
      {purchase}
      <div class="ship">{p["ship"]}</div>
    </div>
  </div>
</main>

<section class="wrap overview" style="border:0;border-bottom:1px solid var(--line)">
  <div class="eyebrow">Overview</div>
  {"".join(f"<p>{e(x)}</p>" for x in p["overview"])}
</section>

<section>
  <div class="wrap">
    <div class="eyebrow">Features</div>
    <div class="features">{feats}</div>
  </div>
</section>

<section class="demo">
  <div class="wrap">
    <div class="eyebrow">Interactive Demo</div>
    <h2>{e(d["title"])}</h2>
    {d["html"]}
  </div>
</section>

<section>
  <div class="wrap two">
    <div><div class="eyebrow">Technical Specifications</div><table>{specs}</table></div>
    <div><div class="eyebrow">In the Box</div><ul class="box">{inbox}</ul></div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="eyebrow">Customer Reviews</div>
    <h2>What our customers are required to say.</h2>
    <div class="reviews">{revs}</div>
  </div>
</section>

<section>
  <div class="wrap faq">
    <div class="eyebrow">FAQ</div>
    {faq}
  </div>
</section>

{paper}

<section>
  <div class="wrap">
    <div class="eyebrow">More From Omni</div>
    <div class="more">{more}</div>
    <div class="legal">{e(p["legal"])}</div>
  </div>
</section>

<footer>
  <div class="wrap">
    <div><strong>◉ OMNI SYNTHETICS</strong><br>We were always here.</div>
    <div>Omni Synthetics is a satirical, fictional company.<br>Any resemblance to real megacorporations is, unfortunately, inevitable.</div>
    <div>© Forever Omni Synthetics. All rights reserved, including yours.</div>
  </div>
</footer>

<script src="product.js"></script>
{INVITE_JS if p.get("invite") else ""}
<script>{d["js"]}
</script>
</body>
</html>
"""


for p in P:
    with open(os.path.join(OUT, p["slug"] + ".html"), "w") as f:
        f.write(page(p))
print("wrote", len(P), "pages")
