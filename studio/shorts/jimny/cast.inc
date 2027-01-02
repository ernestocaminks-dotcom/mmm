// Characters of the Jimny film. apply_cast.py puts them into a COPY of the engine's people_cast.cpp, after the Nagata cast. All designs are our own, nobody's likeness.
/** Hair combed straight back from a high forehead. */
static Hair combedBack() {
  Hair h; h.on = true; h.col = "#231f29"; h.dark = "#0e0c13"; h.hi = "#6b6680"; h.volume = 7; h.top = 17;
  h.line = {{-175, 62}, {-140, 58}, {-112, 48}, {-94, 34, 1}, {-90, 6}, {-80, -18, 1}, {-72, -44}, {-56, -66}, {-30, -74}, {0, -64, 1}, {30, -74}, {56, -66}, {72, -44}, {80, -18, 1}, {90, 6}, {94, 34, 1}, {112, 48}, {140, 58}, {175, 62}};
  h.strands = {{{0, -66, 0}, {2, -84, 0}, {0, -103, 0}}, {{-26, -75, 0}, {-32, -90, 0}, {-40, -103, 0}}, {{26, -75, 0}, {32, -90, 0}, {40, -103, 0}}, {{-52, -68, 0}, {-66, -82, 0}, {-90, -97, 0}}, {{52, -68, 0}, {66, -82, 0}, {90, -97, 0}}, {{-74, -42, 0}, {-90, -52, 0}, {-112, -62, 0}}, {{74, -42, 0}, {90, -52, 0}, {112, -62, 0}}, {{-88, -4, 0}, {-104, -14, 0}, {-124, -22, 0}}, {{88, -4, 0}, {104, -14, 0}, {124, -22, 0}}}; return h;
}
/** Dark suit, white shirt, dark tie with small dots. */
static void suzukiSuit(Canvas& c, const Body& b, double yaw) { suit(c, b, yaw, "#141827", "#3a425c", "#4a2436"); const double x = front(yaw); for (int i = 0; i < 6; i++) for (int k = 0; k < 2; k++) ell(c, x + (k ? 3 : -3), 10 + i * 9 + k * 4, 1.3, 1.3, 0, fillInk(Rgba("#e2c9a8"))); piece(c, [&] { poly(c, {{x + 26, b.h * 0.30}, {x + 40, b.h * 0.29}, {x + 38, b.h * 0.25}, {x + 32, b.h * 0.27}, {x + 27, b.h * 0.24}}); }, Rgba("#f4f5f8"), Rgba(INK), 0.8, 1.2); }
/** Under the eyes only a soft line on each cheek: a slim face. */
static void slim(Canvas& c, double yaw, double pitch) { for (int s : {-1, 1}) { vec3 p = onHead(s * 38, 44, yaw, pitch); if (p.z > 12) line(c, {{p.x, p.y - 11}, {p.x - s * 5, p.y}, {p.x - s * 3, p.y + 12}}, rgba(Rgba("#a8683f"), 0.55), 3); } }
/** Bath: bare shoulders, a folded towel on the head. */
static void bare(Canvas& c, const Body& b, double yaw) { const double x = front(yaw); c.fillStyle(Rgba("#f3c49a")); c.fillRect(-300, -80, 600, 700); for (int s : {-1, 1}) line(c, {{x + s * 8, 16}, {x + s * 28, 10}}, rgba(Rgba("#a8683f"), 0.7), 3); }
static void towel(Canvas& c, double yaw, double pitch) {
  slim(c, yaw, pitch); const Rgba ink(INK); const double x = clamp(yaw, -1.2, 1.2) * 12, y = -112 + pitch * 20;
  for (int i = 1; i >= 0; i--) piece(c, [&] { c.beginPath(); c.roundRect(x - 52 + i * 3, y - 10 + i * 17, 104 - i * 6, 21, 9); }, Rgba(i ? "#dfe6f0" : "#fbfaf4"), ink, 4, 6); line(c, {{x - 44, y - 2}, {x + 44, y - 2}}, Rgba("#5b8fd0"), 5, false);
}
/** The back of a head. The face is under it and never shows. cap: a flat cloth cap. */
static void backOfHead(Canvas& c, const char* col, const char* dark, const char* hi, const char* cap, const char* capDark) {
  const Rgba ink(INK); auto hair = [&] { curve(c, {{-101, -30}, {-103, 14}, {-94, 44, 1}, {-70, 55}, {-34, 62, 1}, {0, 66}, {34, 62, 1}, {70, 55}, {94, 44, 1}, {103, 14}, {101, -30}, {74, -84}, {0, -110}, {-74, -84}}); };
  hair(); paint(c, bothInk(ink, ink, 7)); hair(); paint(c, fillInk(Rgba(col))); hair(); clipped(c, [&] { Gradient g = c.createLinearGradient(-100, -80, 100, 60); g.addColorStop(0, rgba(Rgba(hi), .75)).addColorStop(.35, rgba(Rgba(hi), .05)).addColorStop(.62, rgba(Rgba(dark), .1)).addColorStop(1, rgba(Rgba(dark), .85)); c.fillStyle(Paint(g)); c.fillRect(-130, -130, 260, 220);
    for (int i = -5; i <= 5; i++) penStroke(c, {{i * 9., -60}, {i * 17., -4}, {i * 15.5, 56}}, rgba(ink, .55), 3.2, .3); });
  for (int s : {-1, 1}) penStroke(c, {{s * 16., 70}, {s * 20., 82}, {s * 19., 93}}, rgba(Rgba("#8a4f30"), .6), 3, .4);   // the neck
  if (!cap) return; const Rgba k(cap), d(capDark);
  auto dome = [&] { curve(c, {{-112, -14, 1}, {-122, -44}, {-100, -92}, {-46, -122}, {0, -127}, {46, -122}, {100, -92}, {122, -44}, {112, -14, 1}, {60, -2}, {0, 3}, {-60, -2}}); };
  piece(c, dome, k, ink, 5, 10); dome(); clipped(c, [&] { Gradient g = c.createLinearGradient(-110, -110, 110, 10); g.addColorStop(0, "rgba(255,240,215,.40)").addColorStop(.4, "rgba(255,240,215,0)").addColorStop(1, rgba(d, .85)); c.fillStyle(Paint(g)); c.fillRect(-140, -140, 280, 160); for (int i = -14; i < 15; i++) { line(c, {{i * 9. - 6, -130}, {i * 9. + 6, 10}}, rgba(d, .22), 1.6, false); line(c, {{-130, i * 6. - 60}, {130, i * 6. - 56}}, rgba(d, .20), 1.4, false); }
    for (int s : {-1, 0, 1}) penStroke(c, {{s * 6., -124}, {s * 62., -70}, {s * 74., 4}}, rgba(ink, .7), 3.4, .5); penStroke(c, {{-114, -26}, {0, -12}, {114, -26}}, rgba(ink, .7), 3.6, .8); });
}
static void onoHead(Canvas& c, double, double) { backOfHead(c, "#3a3338", "#1a161b", "#7a6f78", "#7f776b", "#3d3730"); }
static void customerHead(Canvas& c, double, double) { backOfHead(c, "#5a3c2a", "#2e1c12", "#93694a", nullptr, nullptr); }
/** Back of a jacket: yoke, centre seam, hem. */
static void jacketBack(Canvas& c, const Body& b, const char* seamCol, const char* light, const char* legs) {
  const Rgba seam(seamCol), ink(INK); const double h = b.h, end = h * .88; weave(c, b, seam, Rgba(light), 5, 1.2); trousers(c, end, legs); piece(c, [&] { curve(c, {{-34, -24, 1}, {-30, 4}, {0, 9}, {30, 4}, {34, -24, 1}}); }, Rgba(light), ink, 1, 2);
  penStroke(c, {{-80, h * .24}, {0, h * .27}, {80, h * .24}}, seam, 3.6, .8); penStroke(c, {{0, h * .27}, {-1, end}}, seam, 3.6, .8); for (int s : {-1, 1}) penStroke(c, {{s * 34., h * .27}, {s * 38., end}}, rgba(seam, .7), 2.6, .7); c.setLineDash({4, 4}); line(c, {{-80, h * .20}, {0, h * .23}, {80, h * .20}}, rgba(Rgba(light), .9), 2); c.setLineDash({});
  c.fillStyle(rgba(seam, .55)); c.fillRect(-150, h * .60, 300, 12); fold(c, {-b.wm - 2, h * .5}, {-b.wm + 18, h * .55}, {-b.wm + 38, h * .52}, 4, rgba(seam, .8)); fold(c, {b.wm + 2, h * .52}, {b.wm - 16, h * .57}, {b.wm - 36, h * .54}, 4, rgba(seam, .8));
}
static void helperHead(Canvas& c, double, double) { backOfHead(c, "#3a3038", "#1c171d", "#6b5a66", "#4d6a8c", "#24384f"); }
static void helperBack(Canvas& c, const Body& b, double) { jacketBack(c, b, "#22406e", "#6a93cc", "#3f6cab"); }
static void onoCoat(Canvas& c, const Body& b, double) { jacketBack(c, b, "#5a3a20", "#c58f55", "#3c4a46"); }
static void customerBack(Canvas& c, const Body& b, double) { jacketBack(c, b, "#274a3a", "#6ea58a", "#5a5348"); }
/** Front of the customer's cardigan-like jacket. */
static void customerFront(Canvas& c, const Body& b, double yaw) { const Rgba seam("#274a3a"), ink(INK); const double h = b.h, x = front(yaw), end = h * .88; weave(c, b, seam, Rgba("#6ea58a"), 5); trousers(c, end, "#5a5348"); piece(c, [&] { poly(c, {{x - 26, -20}, {x + 26, -20}, {x + 2, 60}, {x - 2, 60}}); }, Rgba("#f4ead2"), ink, 1, 1); penStroke(c, {{x, 58}, {x * .9, end}}, seam, 4.6, .8); for (int s : {-1, 1}) piece(c, [&] { curve(c, {{x + s * 22, -20, 1}, {x + s * 42, -16, 1}, {x + s * 36, 22}, {x + s * 4, 62, 1}, {x + s * 14, 20}}); }, Rgba("#5e9478"), ink, 1.1, 2.6); for (int i = 0; i < 3; i++) button(c, x * .95 + 6, h * (.45 + i * .14), 4.4, Rgba("#e8d7a8")); }
/** Engineer: pale work coat over shirt and tie, pens in the pocket. No name, no logo. */
static void engineerCoat(Canvas& c, const Body& b, double yaw) { const Rgba seam("#8d8a78"), ink(INK); const double h = b.h, x = front(yaw), end = h * .95; weave(c, b, seam, Rgba("#ffffff"), 6, .7); trousers(c, end, "#4a4f63"); piece(c, [&] { poly(c, {{x - 26, -20}, {x + 26, -20}, {x + 2, 74}, {x - 2, 74}}); }, Rgba("#cfe0f2"), ink, 1, 1); piece(c, [&] { poly(c, {{x - 7, 0}, {x + 7, 0}, {x + 8, 48}, {x, 60}, {x - 8, 48}}); }, Rgba("#b5472f"), ink, 1, 1.4); penStroke(c, {{x, 74}, {x * .95, end}}, ink, 3, .7);
  for (int s : {-1, 1}) { piece(c, [&] { curve(c, {{x + s * 20, -20, 1}, {x + s * 42, -14, 1}, {x + s * 38, 34, 1}, {x + s * 2, 78, 1}, {x + s * 14, 28}}); }, Rgba("#f7f3e6"), ink, 1.1, 2.4); } piece(c, [&] { c.beginPath(); c.roundRect(x + 24, h * .38, 27, 25, 3); }, Rgba("#ece6d2"), seam, .8, 1.6); line(c, {{x + 32, h * .33}, {x + 32, h * .42}}, Rgba("#2a4fa8"), 3.6); line(c, {{x + 40, h * .32}, {x + 40, h * .42}}, Rgba("#c8302a"), 3.6); }
/** The helper at the wheel: a plain peaked work cap. */
static void workCap(Canvas& c, double yaw, double pitch) {
  const Rgba ink(INK), k("#4d6a8c"); const double x = clamp(yaw, -1.2, 1.2) * 16, y = -56 + pitch * 26; piece(c, [&] { curve(c, {{x * .4 - 92, y + 2, 1}, {x * .4 - 96, y - 40}, {x * .4 - 52, y - 72}, {x * .4, y - 78}, {x * .4 + 52, y - 72}, {x * .4 + 96, y - 40}, {x * .4 + 92, y + 2, 1}, {x * .4, y + 14}}); }, k, ink, 5, 8); line(c, {{x * .4 - 90, y - 16}, {x * .4, y - 5}, {x * .4 + 90, y - 16}}, Rgba("#34506f"), 4); piece(c, [&] { curve(c, {{x - 80, y, 1}, {x, y + 11}, {x + 80, y, 1}, {x + 60, y + 27}, {x, y + 35}, {x - 60, y + 27}}); }, Rgba("#34506f"), ink, 3, 4);
}
//---ROWS---
    auto suzuki = [&](const char* name) { Cast c; c.name = name; c.body = {.wt = 50, .wm = 55, .wb = 57, .h = 196, .col = "#232a3e"}; c.hair = combedBack(); c.legs = 250; c.h = 1.0; c.outfit = suzukiSuit; c.extra = slim; c.skin = "#f3c49a"; c.nose = "#dc8f64"; c.noseW = 10; c.noseH = 13; c.ears = true; c.eyeX = 29; c.browY = -5; c.brow = "#1b1720"; c.cut = {{{-3.4, 0}, {1.2, 90}, {0.8, 45}, {0.6, 12}, {0.4, -8}}}; return c; };
    add(suzuki("suzuki")); { Cast c = suzuki("suzuki_bath"); c.body.col = "#f3c49a"; c.body.wt = 62; c.body.wm = 66; c.body.wb = 66; c.outfit = bare; c.extra = towel; add(c); }
    { Cast c; c.name = "ono"; c.body = {.wt = 58, .wm = 68, .wb = 72, .h = 184, .cr = .66, .ch = .16, .col = "#a9723c"}; c.legs = 218; c.outfit = onoCoat; c.extra = onoHead; c.skin = "#e8b088"; c.ears = true; add(c); }
    { Cast c; c.name = "customer"; c.body = {.wt = 54, .wm = 62, .wb = 65, .h = 184, .col = "#4a7f66"}; c.hair = parted("#5a3c2a", "#2e1c12", "#93694a", 2); c.legs = 232; c.outfit = customerFront; c.skin = "#f1bd92"; c.nose = "#dd9068"; c.noseW = 16; c.noseH = 11; c.ears = true; c.eyeX = 31; add(c); Cast d = c; d.name = "customer_back"; d.hair.on = false; d.nose = ""; d.outfit = customerBack; d.extra = customerHead; add(d); }
    { Cast c; c.name = "engineer"; c.body = {.wt = 58, .wm = 70, .wb = 74, .h = 194, .col = "#e9e3cf"}; c.hair = parted("#8a8790", "#55525e", "#c4c2cc", 14); c.legs = 224; c.outfit = engineerCoat; c.glasses.on = true; c.eyeX = 33; c.skin = "#efb98f"; c.nose = "#d98a62"; c.noseW = 18; c.noseH = 13; c.ears = true; add(c); }
    { Cast c; c.name = "helper"; c.body = {.wt = 50, .wm = 58, .wb = 60, .h = 180, .col = "#3f6cab"}; c.hair = parted("#3a3038", "#1c171d", "#6b5a66", -4); c.legs = 220; c.outfit = overalls; c.extra = workCap; c.browTop = -33; c.skin = "#eab286"; c.nose = "#d4845c"; c.noseW = 12; c.noseH = 11; c.ears = true; add(c); Cast d = c; d.name = "helper_back"; d.hair.on = false; d.nose = ""; d.outfit = helperBack; d.extra = helperHead; add(d); }
    { Cast c; c.name = "driver_dark"; c.body = {.wt = 54, .wm = 62, .wb = 64, .h = 184, .col = "#15131c"}; c.legs = 218; c.extra = [](Canvas& k, double, double) { backOfHead(k, "#15131c", "#0c0b11", "#2a2634", nullptr, nullptr); }; c.skin = "#1a1720"; add(c); }
