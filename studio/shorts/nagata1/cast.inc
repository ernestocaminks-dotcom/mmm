// Characters of the Nagata series. apply_cast.py puts them into a COPY of the engine's people_cast.cpp.
/** Nagata's hair: black, thick, combed up and to the side. k: how tall. */
static Hair nagataHair(double k) {
  Hair h = quiff(); h.col = "#262531"; h.dark = "#100f17"; h.hi = "#565a78";
  auto low = [&](std::vector<P3>& v) { for (auto& p : v) if (p.y < -58) p.y = -58 + (p.y + 58) * k; };
  for (auto& l : h.locks) { low(l.p); low(l.shine); for (auto& s : l.strands) low(s); } return h;
}
/** The one mark he keeps through every year: a smear of oil on the cheek. */
static void oil(Canvas& c, double yaw, double pitch) {
  vec3 p = onHead(-50, 40, yaw, pitch); if (p.z < 12) return; double k = clamp(p.z / 90, 0.25, 1.0);
  at(c, {.x = p.x, .y = p.y, .sx = k, .sy = 1}, [&] { line(c, {{-13, -7}, {9, -1}}, rgba(Rgba("#2b2734"), 0.62), 7.5); line(c, {{-9, 5}, {12, 9}}, rgba(Rgba("#2b2734"), 0.5), 5.5); });
}
/** Farm: padded green work jacket, collar up, cream jumper. */
static void farmJacket(Canvas& c, const Body& b, double yaw) {
  const Rgba seam("#2f4626"), ink(INK); const double h = b.h, x = front(yaw), end = h * 0.88; weave(c, b, seam, Rgba("#93b06a"), 3); trousers(c, end, "#5a4632");
  for (double y : {0.3, 0.48, 0.66}) penStroke(c, {{-90, h * y - 3}, {x, h * y + 4}, {90, h * y - 3}}, rgba(seam, 0.8), 2.6, 0.8);
  piece(c, [&] { poly(c, {{x - 27, -20}, {x + 27, -20}, {x + 2, 44}, {x - 2, 44}}); }, Rgba("#f0e2c4"), ink, 1, 1); for (int i = -1; i < 2; i++) line(c, {{x + i * 9, -4}, {x + i * 5, 22}}, Rgba("#c9b58c"), 2, false);
  penStroke(c, {{x, 42}, {x * 0.9, end}}, ink, 4, 0.8); for (int s : {-1, 1}) { piece(c, [&] { curve(c, {{x + s * 22, -22, 1}, {x + s * 44, -18, 1}, {x + s * 40, 20}, {x + s * 3, 48, 1}, {x + s * 14, 18}}); }, Rgba("#7d9a55"), ink, 1.1, 2.6); piece(c, [&] { c.beginPath(); c.roundRect(x * 0.8 + s * 33 - 14, h * 0.68, 28, 22, 3); }, Rgba("#6d8a48"), seam, 0.8, 1.6); }
}
/** Dealership mechanic: one-piece blue overalls, nothing written on them. */
static void overalls(Canvas& c, const Body& b, double yaw) {
  const Rgba seam("#1f3c66"), ink(INK); const double h = b.h, x = front(yaw); weave(c, b, seam, Rgba("#7fa8dc"), 5);
  piece(c, [&] { poly(c, {{x - 24, -20}, {x + 24, -20}, {x + 2, 40}, {x - 2, 40}}); }, Rgba("#f4f1e8"), ink, 1, 1); penStroke(c, {{x, 38}, {x * 0.9, h}}, seam, 5.5, 0.8); c.setLineDash({3, 3}); line(c, {{x, 40}, {x * 0.9, h}}, Rgba("#dfe4e6"), 2.4); c.setLineDash({});
  c.fillStyle(Rgba("#2c4d80")); c.fillRect(-150, h * 0.76, 300, 13); line(c, {{-90, h * 0.76}, {90, h * 0.76}}, seam, 2, false); line(c, {{-90, h * 0.76 + 13}, {90, h * 0.76 + 13}}, seam, 2, false); piece(c, [&] { c.beginPath(); c.roundRect(x * 0.9 - 9, h * 0.755, 18, 16, 2); }, Rgba("#c9ced8"), ink, 1, 1.4);
  for (int s : {-1, 1}) { piece(c, [&] { curve(c, {{x + s * 20, -20, 1}, {x + s * 42, -16, 1}, {x + s * 36, 16}, {x + s * 3, 42, 1}, {x + s * 12, 16}}); }, Rgba("#4d7ab8"), ink, 1.1, 2.6); piece(c, [&] { c.beginPath(); c.roundRect(x * 0.85 + s * 31 - 13, h * 0.36, 26, 26, 3); }, Rgba("#4775b4"), seam, 0.8, 1.6); }
  line(c, {{x * 0.85 + 36, h * 0.3}, {x * 0.85 + 34, h * 0.42}}, Rgba("#c9ced8"), 5);   // a spanner in the pocket
}
/** At Trust: a plain grey work jacket over a white tee. No name, no logo. */
static void workJacket(Canvas& c, const Body& b, double yaw) {
  const Rgba seam("#4c5468"), ink(INK); const double h = b.h, x = front(yaw), end = h * 0.86; weave(c, b, seam, Rgba("#c3cbd8"), 4); trousers(c, end, "#38405a");
  piece(c, [&] { poly(c, {{x - 25, -20}, {x + 25, -20}, {x + 3, 62}, {x - 3, 62}}); }, Rgba("#fbf8f0"), ink, 1, 1); penStroke(c, {{x, 60}, {x * 0.9, end}}, seam, 4.6, 0.8);
  for (int s : {-1, 1}) { piece(c, [&] { curve(c, {{x + s * 22, -20, 1}, {x + s * 42, -16, 1}, {x + s * 40, 20}, {x + s * 4, 64, 1}, {x + s * 14, 22}}); }, Rgba("#a7b0c1"), ink, 1.1, 2.6); piece(c, [&] { c.beginPath(); c.roundRect(x * 0.85 + s * 32 - 13, h * 0.42, 26, 24, 3); }, Rgba("#98a1b4"), seam, 0.8, 1.6); }
}
/** After hours: jacket off, dark red tee, oily. */
static void nightTee(Canvas& c, const Body& b, double yaw) {
  const Rgba seam("#5e1f24"), ink(INK); const double h = b.h, x = front(yaw), end = h * 0.86; weave(c, b, seam, Rgba("#d0605a"), 6); trousers(c, end, "#38405a"); penStroke(c, {{x - 27, -8}, {x, 14}, {x + 27, -8}}, seam, 5, 0.6);
  fold(c, {-b.wm - 2, 88}, {-b.wm + 16, 96}, {-b.wm + 34, 92}, 3.6, rgba(seam, 0.8)); fold(c, {b.wm + 2, 94}, {b.wm - 14, 103}, {b.wm - 32, 99}, 3.6, rgba(seam, 0.8)); line(c, {{x + 14, h * 0.5}, {x + 34, h * 0.56}}, rgba(Rgba("#1c1822"), 0.5), 11); line(c, {{x - 32, h * 0.34}, {x - 20, h * 0.42}}, rgba(Rgba("#1c1822"), 0.45), 8);
}
/** Black school uniform with a stand-up collar and gold buttons. */
static void gakuran(Canvas& c, const Body& b, double yaw) {
  const Rgba seam("#0f1020"), ink(INK), gold("#f0b429"); const double h = b.h, x = front(yaw), end = h * 0.92; weave(c, b, seam, Rgba("#4a4d6a"), 4, 0.7); trousers(c, end, "#1d1f33"); piece(c, [&] { c.beginPath(); c.roundRect(x - 30, -20, 60, 26, 4); }, Rgba("#34374f"), Rgba("#6d7190"), 1.2, 2); line(c, {{x - 24, 5}, {x, 9}, {x + 24, 5}}, Rgba("#f4f4f4"), 2.4, false);
  penStroke(c, {{x + 2, 6}, {x + 2, end}}, seam, 3.4, 0.8); for (int i = 0; i < 5; i++) button(c, x + 1, h * (0.14 + i * 0.165), 5, gold);
}
/** Business suit. */
static void suit(Canvas& c, const Body& b, double yaw, const char* dark, const char* light, const char* tie) {
  const Rgba seam(dark), ink(INK); const double h = b.h, x = front(yaw), end = h * 0.95; weave(c, b, seam, Rgba(light), 8, 0.7); trousers(c, end, dark);
  piece(c, [&] { poly(c, {{x - 27, -20}, {x + 27, -20}, {x + 2, h * 0.5}, {x - 2, h * 0.5}}); }, Rgba("#eef1f6"), ink, 1, 1); piece(c, [&] { poly(c, {{x - 7, 0}, {x + 7, 0}, {x + 9, h * 0.38}, {x, h * 0.46}, {x - 9, h * 0.38}}); }, Rgba(tie), ink, 1, 1.4); penStroke(c, {{x, h * 0.5}, {x * 0.95, end}}, ink, 3, 0.7);
  for (int s : {-1, 1}) { piece(c, [&] { curve(c, {{x + s * 20, -20, 1}, {x + s * 40, -14, 1}, {x + s * 36, h * 0.2, 1}, {x + s * 28, h * 0.23, 1}, {x + s * 2, h * 0.52, 1}, {x + s * 14, h * 0.2}}); }, Rgba(light), ink, 1.1, 2.4); } for (int i = 0; i < 2; i++) button(c, x * 0.95 + 5, h * (0.58 + i * 0.12), 4, Rgba("#1a1c28"));
}
static void suitNavy(Canvas& c, const Body& b, double yaw) { suit(c, b, yaw, "#1b2238", "#3b4766", "#7a2f3a"); }
static void suitBrown(Canvas& c, const Body& b, double yaw) { suit(c, b, yaw, "#33261f", "#6b5344", "#2f5a5c"); }
/** Dealership manager: white shirt, green tie, pen in the pocket. */
static void shirtTie(Canvas& c, const Body& b, double yaw) {
  const Rgba seam("#9aa6bd"), ink(INK); const double h = b.h, x = front(yaw), end = h * 0.86; trousers(c, end, "#4a4f63"); penStroke(c, {{x, 20}, {x, end}}, seam, 2.6, 0.7); piece(c, [&] { poly(c, {{x - 7, 10}, {x + 7, 10}, {x + 11, h * 0.52}, {x, h * 0.6}, {x - 11, h * 0.52}}); }, Rgba("#2f8a5c"), ink, 1, 1.6);
  for (int s : {-1, 1}) piece(c, [&] { curve(c, {{x, 10, 1}, {x + s * 28, -20, 1}, {x + s * 36, 8, 1}, {x + s * 18, 30, 1}}); }, Rgba("#ffffff"), ink, 1.1, 2.2); piece(c, [&] { c.beginPath(); c.roundRect(x + 21, h * 0.3, 27, 26, 3); }, Rgba("#f4f7fc"), seam, 0.8, 1.6); line(c, {{x + 40, h * 0.25}, {x + 40, h * 0.38}}, Rgba("#2a4fa8"), 3.6);
}
/** The two senior people are unnamed: the upper half of the face stays in shadow, so nobody can take them for a portrait. */
static void hidden(Canvas& c, double yaw) {
  c.beginPath(); c.arc(0, 0, 101, 0, 2 * PI); clipped(c, [&] { Gradient g = c.createLinearGradient(0, -90, 0, 62); g.addColorStop(0, "rgba(28,24,46,.15)").addColorStop(0.3, "rgba(28,24,46,.93)").addColorStop(0.66, "rgba(28,24,46,.9)").addColorStop(1, "rgba(28,24,46,.0)"); c.fillStyle(Paint(g)); c.fillRect(-120, -120, 240, 240); });
}
/** Short hair with a parting; back: how far it has gone back. */
static Hair parted(const char* col, const char* dark, const char* hi, double back) {
  Hair h; h.on = true; h.col = col; h.dark = dark; h.hi = hi; h.volume = 6; h.top = 9;
  h.line = {{-175, 60}, {-130, 54}, {-104, 40}, {-90, 24}, {-78, 14}, {-70, -20 - back}, {-52, -52 - back}, {-34, -66 - back, 1}, {0, -56 - back}, {34, -52 - back}, {58, -40 - back}, {70, -14}, {78, 14}, {90, 24}, {104, 40}, {130, 54}, {175, 60}};
  h.strands = {{{-34, -100, 0}, {-34, -82, 0}, {-34, -68, 0}}, {{-10, -104, 0}, {6, -84, 0}, {28, -62, 0}}, {{20, -100, 0}, {40, -78, 0}, {56, -52, 0}}, {{-84, -20, 0}, {-88, 4, 0}, {-90, 18, 0}}, {{84, -20, 0}, {88, 4, 0}, {90, 18, 0}}}; return h;
}
/** Policewoman of part 2: a plain dark bowler with a pale band. No badge, no chequers. */
static void bowler(Canvas& c, double yaw, double pitch) {
  const Rgba ink(INK), navy("#20283f"); const double x = clamp(yaw, -1.2, 1.2) * 14, y = -58 + pitch * 24;
  piece(c, [&] { curve(c, {{x * 0.4 - 78, y - 2, 1}, {x * 0.4 - 80, y - 46}, {x * 0.4 - 44, y - 74}, {x * 0.4, y - 80}, {x * 0.4 + 44, y - 74}, {x * 0.4 + 80, y - 46}, {x * 0.4 + 78, y - 2, 1}, {x * 0.4, y + 10}}); }, navy, ink, 5, 8);
  piece(c, [&] { curve(c, {{x * 0.4 - 79, y - 26, 1}, {x * 0.4, y - 15}, {x * 0.4 + 79, y - 26, 1}, {x * 0.4 + 78, y - 6, 1}, {x * 0.4, y + 6}, {x * 0.4 - 78, y - 6, 1}}); }, Rgba("#dfe5ee"), ink, 2.5, 3.5);
  piece(c, [&] { curve(c, {{x * 0.6 - 108, y - 6, 1}, {x * 0.6 - 60, y + 9}, {x * 0.6, y + 14}, {x * 0.6 + 60, y + 9}, {x * 0.6 + 108, y - 6, 1}, {x * 0.6 + 92, y + 12}, {x * 0.6, y + 28}, {x * 0.6 - 92, y + 12}}); }, Rgba("#161c30"), ink, 4, 6);
}
/** Nagata today: the same mark on the cheek, and the lines that came with the years. */
static void years(Canvas& c, double yaw, double pitch) {
  oil(c, yaw, pitch); for (int s : {-1, 1}) { vec3 p = onHead(s * 31, 16, yaw, pitch), q = onHead(s * 52, 2, yaw, pitch); if (p.z > 12) line(c, {{p.x - 13, p.y}, {p.x, p.y + 5}, {p.x + 13, p.y}}, rgba(Rgba("#a8683f"), 0.75), 3); if (q.z > 12) for (int k : {-1, 1}) line(c, {{q.x, q.y + k * 2}, {q.x + s * 11, q.y + k * 7}}, rgba(Rgba("#a8683f"), 0.75), 2.6); }
}
//---ROWS---
    auto nagata = [&](const char* name, double hair, const char* col, void (*fit)(Canvas&, const Body&, double)) { Cast c; c.name = name; c.body = {.wt = 54, .wm = 60, .wb = 62, .h = 182, .col = col}; c.hair = nagataHair(hair); c.legs = 240; c.outfit = fit; c.extra = oil; c.skin = "#f6c79a"; c.nose = "#e59a6c"; c.noseW = 12; c.noseH = 9; c.ears = true; c.eyeX = 30; c.cut = {{{2.2, 90}, {2.6, 90}, {1.0, 38}, {1.2, 12}, {0.6, -8}}}; return c; };
    { Cast c = nagata("nagata_farm", 0.55, "#5f7d3c", farmJacket); c.body.wt = 50; c.body.wm = 57; c.legs = 226; add(c); }
    add(nagata("nagata_mech", 0.75, "#3f6cab", overalls)); add(nagata("nagata_trust", 0.9, "#8a94a8", workJacket)); add(nagata("nagata_night", 0.9, "#a8383c", nightTee)); add(nagata("nagata_98", 1.0, "#26263a", raceJacket));
    { Cast c = nagata("nagata_school", 0.55, "#2b2d44", gakuran); c.body.wt = 50; c.body.wm = 56; c.legs = 226; add(c); }
    { Cast c; c.name = "pupil_a"; c.body = {.wt = 50, .wm = 56, .wb = 58, .h = 176, .col = "#2b2d44"}; c.hair = parted("#2f2a30", "#141218", "#5a5260", -6); c.legs = 216; c.outfit = gakuran; c.skin = "#eeb98e"; c.nose = "#d98e66"; c.noseW = 13; c.noseH = 10; c.ears = true; c.eyeX = 31; add(c); }
    { Cast c; c.name = "pupil_b"; c.body = {.wt = 54, .wm = 66, .wb = 68, .h = 170, .col = "#2b2d44"}; c.hair = curls(); c.hair.col = "#2a2630"; c.hair.dark = "#131118"; c.hair.hi = "#55506a"; c.legs = 200; c.outfit = gakuran; c.glasses.on = true; c.skin = "#f8cda4"; c.nose = "#e59a78"; c.noseW = 15; c.noseH = 11; c.ears = true; add(c); }
    { Cast c; c.name = "worker_a"; c.body = {.wt = 58, .wm = 74, .wb = 78, .h = 186, .col = "#8a94a8"}; c.hair = parted("#3a3038", "#1c171d", "#6b5a66", 10); c.legs = 222; c.outfit = workJacket; c.skin = "#edb588"; c.nose = "#d4845c"; c.noseW = 18; c.noseH = 14; c.ears = true; add(c); }
    { Cast c; c.name = "worker_b"; c.body = {.wt = 48, .wm = 56, .wb = 62, .h = 184, .col = "#8a94a8"}; c.hair = bob(); c.hair.col = "#2c2734"; c.hair.dark = "#15121c"; c.hair.hi = "#5a5270"; c.browTop = -33; c.legs = 226; c.outfit = workJacket; c.skin = "#f8cfa8"; c.nose = "#e59a78"; c.noseW = 10; c.noseH = 9; add(c); }
    { Cast c; c.name = "worker_c"; c.body = {.wt = 54, .wm = 60, .wb = 62, .h = 190, .col = "#8a94a8"}; c.hair = curls(); c.hair.col = "#2a2630"; c.hair.dark = "#131118"; c.hair.hi = "#55506a"; c.legs = 250; c.outfit = workJacket; c.glasses.on = true; c.skin = "#e2a678"; c.nose = "#c57a52"; c.noseW = 13; c.noseH = 16; c.ears = true; add(c); }
    { Cast c; c.name = "senior_a"; c.body = {.wt = 60, .wm = 64, .wb = 66, .h = 204, .col = "#2c3650"}; c.hair = parted("#8f94a6", "#5b6076", "#c3c8d6", 12); c.legs = 258; c.h = 1.04; c.outfit = suitNavy; c.extra = [](Canvas& k, double y, double p) { hidden(k, y); }; c.skin = "#d9a987"; c.nose = "#b9805e"; c.noseW = 13; c.noseH = 13; c.ears = true; add(c); }
    { Cast c; c.name = "senior_b"; c.body = {.wt = 66, .wm = 86, .wb = 88, .h = 196, .cr = 0.64, .ch = 0.18, .col = "#4d3b30"}; c.hair = parted("#2d2a33", "#16141c", "#55526a", 0); c.legs = 216; c.h = 0.95; c.outfit = suitBrown; c.extra = [](Canvas& k, double y, double p) { hidden(k, y); }; c.skin = "#e0b08c"; c.nose = "#c08862"; c.noseW = 18; c.noseH = 12; c.ears = true; add(c); }
    { Cast c; c.name = "dealer"; c.body = {.wt = 60, .wm = 72, .wb = 76, .h = 190, .col = "#eef2f8"}; c.hair = parted("#3a3038", "#1c171d", "#665866", 6); c.legs = 236; c.outfit = shirtTie; c.glasses.on = true; c.skin = "#f1bd92"; c.nose = "#dd9068"; c.noseW = 17; c.noseH = 13; c.ears = true; c.eyeX = 32; add(c); }
    { Cast c = nagata("nagata_2020", 0.8, "#23242e", raceJacket); c.hair.col = "#6f717e"; c.hair.dark = "#3b3c48"; c.hair.hi = "#b9bcc8"; c.body.wm = 68; c.body.wb = 70; c.extra = years; add(c); }
    { Cast c; c.name = "wpc"; c.body = {.wt = 50, .wm = 60, .wb = 66, .h = 184, .col = "#d6e52c"}; c.hair = bob(); c.hair.col = "#8a5a34"; c.hair.dark = "#5a361e"; c.hair.hi = "#b98250"; c.browTop = -33; c.legs = 226; c.outfit = policeVest; c.extra = bowler; c.skin = "#f6cdb0"; c.nose = "#e2957a"; c.noseW = 11; c.noseH = 9; add(c); }
