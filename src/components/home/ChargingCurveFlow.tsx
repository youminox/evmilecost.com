export default function ChargingCurveFlow() {
  return (
    <section className="bg-[#06131a] py-20 text-white overflow-hidden">
      <div className="wrap grid items-center gap-12 lg:grid-cols-[1fr_1.08fr]">
        <div data-reveal>
          <span className="eyebrow !text-[#a3e635]">Wall-to-Wheel Physics</span>
          <h2 className="section-title mt-3 text-white">
            Why 1 kWh on the Meter Is Not 1 kWh in the Battery
          </h2>
          <p className="mt-4 text-base text-white/75 leading-relaxed">
            Every charging session loses energy in the onboard AC rectifier, battery thermal conditioning, and cable resistance. Paying at the wall means factoring{" "}
            <strong className="text-white">15% loss on 120V Level 1</strong>,{" "}
            <strong className="text-white">11% on 240V Level 2</strong>, and{" "}
            <strong className="text-white">6% on DC fast chargers</strong>.
          </p>

          <div className="mt-6 grid gap-3 sm:grid-cols-3">
            {[
              { title: "Level 1 (120V)", loss: "15% Wall Loss", eff: "85% Net" },
              { title: "Level 2 (240V)", loss: "11% Wall Loss", eff: "89% Net" },
              { title: "DC Fast (400V+)", loss: "6% Wall Loss", eff: "94% Net" },
            ].map((item) => (
              <div key={item.title} className="rounded-2xl border border-white/15 bg-white/5 p-4">
                <p className="text-xs font-bold text-[#38bdf8]">{item.title}</p>
                <p className="mt-1 font-display text-lg font-extrabold text-white">{item.eff}</p>
                <p className="text-[11px] text-white/60">{item.loss}</p>
              </div>
            ))}
          </div>
        </div>

        <div className="gel-scene rounded-3xl border border-white/15 bg-[#0a1f2b] p-6 shadow-2xl" data-reveal>
          <p className="text-xs font-bold uppercase tracking-wider text-white/60 mb-3">
            Animated Energy Flow · DC Fast Charge Taper (10% → 80% vs. 80% → 100%)
          </p>
          <svg viewBox="0 0 520 260" className="w-full h-auto" role="img" aria-label="EV charging taper and loss diagram">
            <rect x="10" y="10" width="500" height="240" rx="18" fill="#06131a" stroke="rgba(255,255,255,0.12)" />
            {/* Grid lines */}
            <line x1="50" y1="205" x2="480" y2="205" stroke="rgba(255,255,255,0.18)" strokeWidth="1.5" />
            <line x1="50" y1="45" x2="50" y2="205" stroke="rgba(255,255,255,0.18)" strokeWidth="1.5" />
            {/* Optimal 10-80% zone */}
            <rect x="52" y="45" width="305" height="160" fill="rgba(16,185,129,0.12)" />
            {/* Taper zone */}
            <rect x="357" y="45" width="123" height="160" fill="rgba(245,158,11,0.12)" />
            {/* Curve */}
            <path
              d="M 55 170 Q 95 62 165 62 L 295 86 L 357 122 L 420 175 L 472 198"
              fill="none"
              stroke="#34d399"
              strokeWidth="4"
              strokeLinecap="round"
              className="fiber-strand"
            />
            <text x="125" y="34" fill="#a3e635" fontSize="12" fontWeight="700">
              Sweet Spot: 10%–80% SoC (Fastest $/min)
            </text>
            <text x="366" y="34" fill="#fbbf24" fontSize="11" fontWeight="700">
              80%–100% Taper
            </text>
            <text x="54" y="226" fill="rgba(255,255,255,0.65)" fontSize="11">10% SoC</text>
            <text x="342" y="226" fill="#a3e635" fontSize="11" fontWeight="700">80% Unplug</text>
            <text x="452" y="226" fill="#fbbf24" fontSize="11">100%</text>
          </svg>
        </div>
      </div>
    </section>
  );
}
