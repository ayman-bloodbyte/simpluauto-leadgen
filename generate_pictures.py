from pathlib import Path


OUTPUT_DIR = Path("generated_images")


def aurora_mountains() -> str:
    return """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900">
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#081229"/>
      <stop offset="45%" stop-color="#152a56"/>
      <stop offset="100%" stop-color="#3e6b8f"/>
    </linearGradient>
    <linearGradient id="water" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#224d68"/>
      <stop offset="100%" stop-color="#09141d"/>
    </linearGradient>
    <linearGradient id="auroraA" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#69ffe0" stop-opacity="0"/>
      <stop offset="45%" stop-color="#69ffe0" stop-opacity="0.75"/>
      <stop offset="100%" stop-color="#9a7dff" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="auroraB" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#8bf6ff" stop-opacity="0"/>
      <stop offset="50%" stop-color="#8bf6ff" stop-opacity="0.65"/>
      <stop offset="100%" stop-color="#63ff9b" stop-opacity="0"/>
    </linearGradient>
    <filter id="blurXL">
      <feGaussianBlur stdDeviation="36"/>
    </filter>
    <filter id="blurM">
      <feGaussianBlur stdDeviation="10"/>
    </filter>
  </defs>
  <rect width="1600" height="900" fill="url(#sky)"/>
  <g fill="#ffffff" opacity="0.9">
    <circle cx="120" cy="90" r="2.2"/>
    <circle cx="260" cy="140" r="1.8"/>
    <circle cx="410" cy="70" r="2.4"/>
    <circle cx="560" cy="120" r="1.6"/>
    <circle cx="720" cy="92" r="2.1"/>
    <circle cx="860" cy="150" r="1.9"/>
    <circle cx="1010" cy="80" r="2.2"/>
    <circle cx="1160" cy="115" r="1.5"/>
    <circle cx="1300" cy="84" r="2.3"/>
    <circle cx="1450" cy="138" r="1.7"/>
    <circle cx="1520" cy="70" r="2"/>
    <circle cx="340" cy="190" r="1.4"/>
    <circle cx="940" cy="205" r="1.3"/>
    <circle cx="1240" cy="182" r="1.6"/>
  </g>
  <circle cx="1230" cy="185" r="72" fill="#eff8ff" opacity="0.88"/>
  <path d="M-120 250 C150 120, 320 130, 530 250 S920 345, 1210 205 S1560 95, 1730 240 L1730 420 L-120 420 Z"
        fill="url(#auroraA)" filter="url(#blurXL)"/>
  <path d="M-80 310 C180 180, 350 180, 570 300 S980 390, 1240 280 S1550 170, 1700 310 L1700 420 L-80 420 Z"
        fill="url(#auroraB)" filter="url(#blurXL)"/>
  <rect y="520" width="1600" height="380" fill="url(#water)"/>
  <path d="M0 530 L190 340 L340 500 L520 250 L710 480 L910 310 L1130 520 L1290 380 L1490 540 L1600 480 L1600 900 L0 900 Z"
        fill="#17222d"/>
  <path d="M0 565 L220 430 L390 560 L600 340 L790 560 L980 430 L1180 590 L1360 470 L1600 610 L1600 900 L0 900 Z"
        fill="#243645"/>
  <path d="M0 540 L190 340 L340 500 L520 250 L710 480 L910 310 L1130 520 L1290 380 L1490 540 L1600 480"
        fill="none" stroke="#d9f5ff" stroke-opacity="0.55" stroke-width="3"/>
  <g opacity="0.35" filter="url(#blurM)">
    <path d="M-120 610 C150 480, 320 490, 530 610 S920 705, 1210 565 S1560 455, 1730 600 L1730 690 L-120 690 Z"
          fill="url(#auroraA)"/>
    <path d="M-80 670 C180 540, 350 540, 570 660 S980 750, 1240 640 S1550 530, 1700 670 L1700 740 L-80 740 Z"
          fill="url(#auroraB)"/>
  </g>
  <path d="M0 610 Q200 590 370 620 T740 625 T1110 615 T1600 630 L1600 900 L0 900 Z"
        fill="#0a1016" opacity="0.55"/>
</svg>
"""


def neon_city() -> str:
    return """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900">
  <defs>
    <linearGradient id="night" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#090014"/>
      <stop offset="60%" stop-color="#26104f"/>
      <stop offset="100%" stop-color="#4b0b5f"/>
    </linearGradient>
    <linearGradient id="sun" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#ffd38a"/>
      <stop offset="55%" stop-color="#ff7cc8"/>
      <stop offset="100%" stop-color="#ff5af2"/>
    </linearGradient>
    <linearGradient id="gridGlow" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#48f6ff"/>
      <stop offset="100%" stop-color="#d35bff"/>
    </linearGradient>
    <filter id="glow">
      <feGaussianBlur stdDeviation="5" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
  </defs>
  <rect width="1600" height="900" fill="url(#night)"/>
  <g opacity="0.9">
    <circle cx="800" cy="310" r="180" fill="url(#sun)"/>
    <g stroke="#6f1f83" stroke-width="10" opacity="0.5">
      <line x1="620" y1="210" x2="980" y2="210"/>
      <line x1="620" y1="250" x2="980" y2="250"/>
      <line x1="620" y1="290" x2="980" y2="290"/>
      <line x1="620" y1="330" x2="980" y2="330"/>
      <line x1="620" y1="370" x2="980" y2="370"/>
      <line x1="620" y1="410" x2="980" y2="410"/>
    </g>
  </g>
  <g stroke="url(#gridGlow)" stroke-width="2" opacity="0.75" filter="url(#glow)">
    <line x1="0" y1="610" x2="1600" y2="610"/>
    <line x1="0" y1="670" x2="1600" y2="670"/>
    <line x1="0" y1="730" x2="1600" y2="730"/>
    <line x1="0" y1="790" x2="1600" y2="790"/>
    <line x1="0" y1="850" x2="1600" y2="850"/>
    <line x1="250" y1="610" x2="800" y2="900"/>
    <line x1="430" y1="610" x2="880" y2="900"/>
    <line x1="610" y1="610" x2="960" y2="900"/>
    <line x1="790" y1="610" x2="1040" y2="900"/>
    <line x1="970" y1="610" x2="1120" y2="900"/>
    <line x1="1150" y1="610" x2="1200" y2="900"/>
    <line x1="1350" y1="610" x2="1280" y2="900"/>
    <line x1="250" y1="610" x2="-300" y2="900"/>
    <line x1="430" y1="610" x2="-80" y2="900"/>
    <line x1="610" y1="610" x2="140" y2="900"/>
    <line x1="790" y1="610" x2="360" y2="900"/>
    <line x1="970" y1="610" x2="580" y2="900"/>
    <line x1="1150" y1="610" x2="800" y2="900"/>
    <line x1="1350" y1="610" x2="1020" y2="900"/>
  </g>
  <g fill="#13091f">
    <rect x="30" y="350" width="120" height="260"/>
    <rect x="140" y="290" width="95" height="320"/>
    <rect x="220" y="390" width="140" height="220"/>
    <rect x="340" y="250" width="110" height="360"/>
    <rect x="430" y="330" width="120" height="280"/>
    <rect x="520" y="230" width="95" height="380"/>
    <rect x="590" y="410" width="120" height="200"/>
    <rect x="980" y="360" width="110" height="250"/>
    <rect x="1060" y="240" width="130" height="370"/>
    <rect x="1160" y="320" width="105" height="290"/>
    <rect x="1240" y="210" width="130" height="400"/>
    <rect x="1350" y="370" width="95" height="240"/>
    <rect x="1430" y="280" width="140" height="330"/>
  </g>
  <g fill="#6ffcff" opacity="0.85" filter="url(#glow)">
    <rect x="70" y="390" width="10" height="16"/>
    <rect x="90" y="430" width="10" height="16"/>
    <rect x="165" y="320" width="12" height="18"/>
    <rect x="195" y="360" width="12" height="18"/>
    <rect x="373" y="292" width="12" height="18"/>
    <rect x="470" y="360" width="12" height="18"/>
    <rect x="547" y="265" width="12" height="18"/>
    <rect x="554" y="310" width="12" height="18"/>
    <rect x="1015" y="392" width="12" height="18"/>
    <rect x="1095" y="275" width="12" height="18"/>
    <rect x="1118" y="325" width="12" height="18"/>
    <rect x="1275" y="250" width="12" height="18"/>
    <rect x="1303" y="300" width="12" height="18"/>
    <rect x="1472" y="325" width="12" height="18"/>
  </g>
  <rect y="600" width="1600" height="300" fill="#09030f"/>
</svg>
"""


def botanical_dream() -> str:
    return """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900">
  <defs>
    <radialGradient id="bg" cx="50%" cy="45%" r="70%">
      <stop offset="0%" stop-color="#fff7ef"/>
      <stop offset="55%" stop-color="#ffe6d6"/>
      <stop offset="100%" stop-color="#f8c8c8"/>
    </radialGradient>
    <linearGradient id="stem" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#256b5a"/>
      <stop offset="100%" stop-color="#11392f"/>
    </linearGradient>
    <filter id="soft">
      <feGaussianBlur stdDeviation="8"/>
    </filter>
  </defs>
  <rect width="1600" height="900" fill="url(#bg)"/>
  <g opacity="0.4" filter="url(#soft)">
    <circle cx="260" cy="170" r="120" fill="#ffd9af"/>
    <circle cx="1370" cy="220" r="140" fill="#f9b8c6"/>
    <circle cx="1160" cy="720" r="180" fill="#f1c3ff"/>
  </g>
  <g fill="none" stroke="url(#stem)" stroke-linecap="round">
    <path d="M800 900 C790 720, 760 610, 700 520 C650 450, 575 420, 540 350" stroke-width="12"/>
    <path d="M825 900 C838 760, 870 650, 940 560 C1010 470, 1080 450, 1140 370" stroke-width="12"/>
    <path d="M760 900 C730 770, 680 700, 590 640 C520 595, 445 570, 370 520" stroke-width="10"/>
    <path d="M860 900 C905 780, 970 705, 1070 650 C1160 600, 1230 560, 1290 505" stroke-width="10"/>
  </g>
  <g transform="translate(540 345)">
    <ellipse cx="0" cy="0" rx="85" ry="36" fill="#5fc592" transform="rotate(-50)"/>
    <ellipse cx="70" cy="-54" rx="82" ry="34" fill="#8de0ab" transform="rotate(-15)"/>
    <ellipse cx="124" cy="-10" rx="88" ry="35" fill="#b8f1bc" transform="rotate(23)"/>
    <ellipse cx="78" cy="62" rx="84" ry="34" fill="#9fdba2" transform="rotate(58)"/>
    <circle cx="62" cy="8" r="46" fill="#fff7cf"/>
    <circle cx="62" cy="8" r="20" fill="#e59c5e"/>
  </g>
  <g transform="translate(1140 365)">
    <ellipse cx="-86" cy="-8" rx="88" ry="35" fill="#c18df2" transform="rotate(-35)"/>
    <ellipse cx="-8" cy="-78" rx="84" ry="34" fill="#f2a7de" transform="rotate(6)"/>
    <ellipse cx="74" cy="-25" rx="90" ry="36" fill="#ffcadf" transform="rotate(45)"/>
    <ellipse cx="36" cy="62" rx="86" ry="34" fill="#ffd7a8" transform="rotate(85)"/>
    <circle cx="0" cy="0" r="48" fill="#fff3d3"/>
    <circle cx="0" cy="0" r="20" fill="#d96c7a"/>
  </g>
  <g transform="translate(360 520)">
    <ellipse cx="-42" cy="-30" rx="70" ry="28" fill="#9dd9a4" transform="rotate(-38)"/>
    <ellipse cx="28" cy="-70" rx="68" ry="28" fill="#c4edb0" transform="rotate(6)"/>
    <ellipse cx="82" cy="-18" rx="72" ry="28" fill="#e4f7c3" transform="rotate(42)"/>
    <circle cx="20" cy="-18" r="34" fill="#fff6dd"/>
    <circle cx="20" cy="-18" r="15" fill="#d6a14f"/>
  </g>
  <g transform="translate(1295 510)">
    <ellipse cx="-46" cy="-28" rx="72" ry="30" fill="#86d7d2" transform="rotate(-42)"/>
    <ellipse cx="24" cy="-75" rx="70" ry="28" fill="#99e5f2" transform="rotate(4)"/>
    <ellipse cx="78" cy="-18" rx="74" ry="30" fill="#d3f1ff" transform="rotate(38)"/>
    <circle cx="18" cy="-18" r="35" fill="#fff7f0"/>
    <circle cx="18" cy="-18" r="15" fill="#7f8ae6"/>
  </g>
  <g fill="#ffffff" opacity="0.55">
    <circle cx="280" cy="130" r="6"/>
    <circle cx="420" cy="215" r="4"/>
    <circle cx="1320" cy="155" r="5"/>
    <circle cx="1190" cy="250" r="4"/>
    <circle cx="980" cy="120" r="5"/>
  </g>
</svg>
"""


def write_picture(name: str, svg: str) -> None:
    (OUTPUT_DIR / name).write_text(svg, encoding="utf-8")


def main() -> None:
    OUTPUT_DIR.mkdir(exist_ok=True)
    write_picture("picture-1-aurora-mountains.svg", aurora_mountains())
    write_picture("picture-2-neon-city.svg", neon_city())
    write_picture("picture-3-botanical-dream.svg", botanical_dream())
    print(f"Wrote 3 SVG images to {OUTPUT_DIR.resolve()}")


if __name__ == "__main__":
    main()
