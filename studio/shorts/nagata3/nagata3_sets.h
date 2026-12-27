// Sets and props of part 3: the speed board, the apron beside the ring, the V12, turbos, radiators. No badge, no logo, no plate, no company name.
#pragma once
#include "nagata3_gtr.h"
// ------------------------------------------------------------------ the board. A height scale of our own: every mark stands where its speed puts it, 0.10 m for each mile an hour
inline double boardY(double mph) { return 0.62 + (mph - 222.6) * 0.10; }
struct Board { N node = group(), climb = group(); Glow g222, g236, g234, g249; Mat l222, l236, l249, bar; N slot;
  void show(double a222, double a236, double a234, double a249, double top) {   // brightness of each mark, and how high the light column stands (mph)
    auto set = [](Glow& g, Mat l, double k) { g.m->s.emit = 1.7 * k; g.m->s.opacity = clamp(k); g.n->visible = k > 0.01; if (l) { l->s.emit = 1.7 * k; l->s.opacity = clamp(k); } };
    set(g222, l222, a222); set(g236, l236, a236); set(g234, nullptr, a234); set(g249, l249, a249); slot->visible = a249 > 0.01; double h = std::max(0.001, boardY(top) - 0.16); climb->visible = top > 200; climb->scl = {1, h, 1}; climb->pos = {-0.98, 0.16 + h / 2, 0.075}; } };
inline std::shared_ptr<Board> board() {
  auto b = std::make_shared<Board>(); Mat fr = L("#8a90a4", 0, 0.45, 0.2), face = L("#0e1120", 0, 0.7), post = L("#6a7086", 0, 0.5, 0.15), dim = L("#1b2038", 0, 0.8); N s = group();
  s->add(box({2.62, 3.86, 0.10}, {0, 1.93, 0}, fr, {.r = 0.03})); s->add(box({2.46, 3.70, 0.04}, {0, 1.93, 0.045}, face)); for (int q : {-1, 1}) s->add(box({0.12, 4.4, 0.12}, {q * 0.95, 1.4, -0.12}, post)); for (int i = 0; i < 10; i++) s->add(box({2.30, 0.006, 0.01}, {0, 0.34 + i * 0.36, 0.067}, dim)); s->add(box({0.17, 3.5, 0.01}, {-0.98, 1.92, 0.067}, dim)); b->node->add(bake(s));
  auto line = [&](double y, const char* col, double w) { Mat m = uniqueMat(col, {.emit = 0, .local = true, .opacity = 1, .blend = Blend::Alpha, .offset = -2}); N n = mesh(planeGeo(w, 0.045), m, {0, y, 0.082}); n->cast = false; b->node->add(n); return m; };
  b->l222 = line(boardY(222.6), "#ffb23a", 2.30); b->l236 = line(boardY(236.1), "#ff5a3c", 2.30); b->l249 = line(boardY(248.5), "#8fa4d8", 2.30);
  auto num = [&](const char* t, double y, const char* col) { Glow g = glow(t, 1.50, 0.46, {0.14, y, 0.084}, col, {}, 330); b->node->add(g.n); return g; };
  b->g222 = num("222", boardY(222.6) - 0.24, "#ffb23a"); b->g236 = num("236", boardY(236.1) + 0.26, "#ff5a3c"); b->g234 = num("234", boardY(234.4) - 0.25, "#ffe08a"); b->g249 = num("249", boardY(248.5) + 0.26, "#8fa4d8");
  { N f = group(); Mat m = L("#5c6a9a", 0.25); for (double y : {-0.27, 0.27}) f->add(box({1.62, 0.018, 0.012}, {0, y, 0}, m)); for (double x : {-0.81, 0.81}) f->add(box({0.018, 0.55, 0.012}, {x, 0, 0}, m)); f->pos = {0.14, boardY(248.5) + 0.26, 0.080}; b->slot = f; b->node->add(f); }
  b->bar = uniqueMat("#ffd66a", {.emit = 1.5, .local = true}); N c = box({0.15, 1, 0.012}, {0, 0, 0}, b->bar); c->cast = false; b->climb->add(c); b->node->add(b->climb); b->show(1, 0, 0, 0, 0); return b;
}
/** Five bars and one marked line. Their heights keep the order and the steps of the five listed runs, stretched; no figure stands on them. */
struct Bars { N node = group(); std::vector<N> bar; std::vector<Mat> m; Mat line; };
inline std::shared_ptr<Bars> bars() {
  auto b = std::make_shared<Bars>(); N s = group(); s->add(box({3.1, 3.86, 0.10}, {0, 1.93, 0}, L("#8a90a4", 0, 0.45, 0.2), {.r = 0.03})); s->add(box({2.94, 3.70, 0.04}, {0, 1.93, 0.045}, L("#0e1120", 0, 0.7))); for (int q : {-1, 1}) s->add(box({0.12, 4.4, 0.12}, {q * 1.15, 1.4, -0.12}, L("#6a7086", 0, 0.5, 0.15))); b->node->add(bake(s));
  for (int i = 0; i < 5; i++) { Mat m = uniqueMat(i == 2 ? "#ffcf4a" : "#d99a2c", {.emit = 1.0, .local = true}); N n = box({0.38, 1, 0.02}, {0, 0, 0}, m); n->cast = false; b->bar.push_back(n); b->m.push_back(m); b->node->add(n); }
  b->line = uniqueMat("#f4f6ff", {.emit = 1.4, .local = true}); N l = box({2.80, 0.040, 0.02}, {0, 1.50, 0.095}, b->line); l->cast = false; b->node->add(l); return b;
}
inline double barTop(int i) { static const double v[5] = {353.88, 356.87, 358.22, 355.11, 356.21}; return 1.50 + (v[i] - 350) * 0.205; }

// ------------------------------------------------------------------ the apron: a flat pad beside the test track, early, the sun already up. Camera stands at +z and looks to -z
inline W apron(double pano = 0) {
  auto w = std::make_shared<World>("golden"); breathe(*w, {.place = "field", .strength = 0.4}); w->sun({0.62, 0.36, 0.62}); Look& K = w->look; K.bloom *= 0.45; K.expo *= 0.86; contrast(K, 1.0, 0.80); K.face.cast = "#fff4e6"; w->cine = {.dof = 3, .top = 0}; (void)pano;
  N s = group(); s->add(box({900, 1, 900}, {0, -0.56, 0}, surf("#8d8446", {.pattern = Pat::Grass}))); s->add(box({40, 1, 22}, {0, -0.5, -1}, surf("#5a5c70", {.pattern = Pat::Asphalt}))); s->add(box({400, 1.0, 17}, {0, -0.53, -24}, surf("#3f4258", {.pattern = Pat::Asphalt}))); Mat wh = surf("#f6f2e4", {.emit = 0.2}); for (double z : {-15.8, -32.2}) s->add(box({400, 0.02, 0.22}, {0, -0.02, z}, wh)); for (int i = 0; i < 40; i++) for (double z : {-21.2, -26.8}) s->add(box({3.4, 0.02, 0.16}, {-180. + i * 9, -0.02, z}, wh));
  Mat rail = surf("#c4c9d4", {.pattern = Pat::Metal}); s->add(box({400, 0.34, 0.06}, {0, 0.62, -34.6}, rail)); std::vector<Put> po; for (int i = 0; i < 90; i++) po.push_back({{-200 + i * 4.5, 0.35, -34.7}}); s->add(many(boxGeo(0.10, 0.8, 0.10), rail, po));
  rng r(8); std::vector<Put> tr; for (int i = 0; i < 260; i++) tr.push_back({{-190 + r() * 380, 1.0, -44 - 110 * r()}, 1.6 + r() * 2.4}); s->add(many(icoGeo(1, 1), surf("#5a6a38"), tr)); for (double z : {-9.6, 9.0}) s->add(box({40, 0.02, 0.14}, {0, 0.008, z}, wh)); w->add(bake(s)); w->nearShadow = {{0, 0.9, -1}, 12}; return w;
}
/** A dark hall with a shiny floor and three coloured lamps: the place where parts change cars. */
inline W hall() { auto w = inside(false); w->look.sun.k = 0.8; N s = group(); s->add(box({60, 0.2, 60}, {0, -0.1, 0}, surf("#33364a", {.pattern = Pat::Asphalt, .rough = 0.35, .env = 0.25}))); s->add(box({60, 14, 0.2}, {0, 7, -6.5}, surf("#454c70", {.pattern = Pat::Block, .w = 1.6, .h = 0.8}))); for (double x : {-3.6, 0., 3.6}) s->add(box({0.22, 7, 0.3}, {x, 3.5, -6.3}, surf("#4a5070", {.pattern = Pat::Metal}))); w->add(bake(s)); return w; }

// ------------------------------------------------------------------ the V12: two rows of six in a V. About 0.95 long, front along +x
inline N v12motor() {
  N s = group(); Mat iron = L("#7a8498", 0, 0.5, 0.2), alu = L("#a4acbc", 0, 0.38, 0.35), dark = L("#23252f"), red = L("#b5382a", 0, 0.4, 0.15), pipe = L("#c9a06a", 0, 0.35, 0.3);
  s->add(box({0.86, 0.24, 0.26}, {0, -0.10, 0}, iron, {.r = 0.03})); s->add(box({0.74, 0.12, 0.22}, {0, -0.27, 0}, dark, {.r = 0.04}));
  for (int q : {-1, 1}) { N b = group(); b->add(box({0.86, 0.20, 0.17}, {0, 0.13, 0}, iron, {.r = 0.02})); b->add(box({0.88, 0.075, 0.19}, {0, 0.26, 0}, red, {.r = 0.025})); for (int i = 0; i < 6; i++) { b->add(cyl(0.022, 0.03, dark, {-0.35 + i * 0.14, 0.305, 0})); b->add(bar({-0.35 + i * 0.14, 0.13, q * 0.08}, {-0.35 + i * 0.14, -0.02, q * 0.19}, 0.045, pipe, true)); } b->add(bar({-0.38, -0.03, q * 0.19}, {0.38, -0.03, q * 0.19}, 0.06, pipe, true)); b->rot = euler(q * 0.60, 0, 0); s->add(b); }
  s->add(box({0.72, 0.09, 0.15}, {0, 0.30, 0}, alu, {.r = 0.035})); for (int i = 0; i < 6; i++) for (int q : {-1, 1}) s->add(bar({-0.31 + i * 0.124, 0.29, q * 0.05}, {-0.31 + i * 0.124, 0.17, q * 0.13}, 0.04, alu, true));
  s->add(cyl(0.11, 0.05, dark, {0.46, -0.10, 0}, {0, 0, PI / 2})); s->add(cyl(0.075, 0.055, alu, {0.46, 0.08, 0.10}, {0, 0, PI / 2})); s->add(cyl(0.06, 0.055, alu, {0.46, 0.08, -0.10}, {0, 0, PI / 2})); s->add(cyl(0.14, 0.24, iron, {-0.53, -0.08, 0}, {0, 0, PI / 2})); return bake(s);
}
/** A turbocharger: two snail shells back to back, a mouth in front. */
inline N turbo() { N s = group(); Mat alu = L("#a8b0c0", 0, 0.34, 0.4), hot = L("#9a7a58", 0, 0.45, 0.2), dark = L("#14151d"); s->add(mesh(torusGeo(0.080, 0.042, 16, 40), alu, {0.07, 0, 0}, euler(0, PI / 2, 0))); s->add(cyl(0.085, 0.07, alu, {0.07, 0, 0}, {0, 0, PI / 2}, 36)); s->add(cyl(0.060, 0.10, alu, {0.13, 0, 0}, {0, 0, PI / 2}, 36)); s->add(cyl(0.050, 0.104, dark, {0.131, 0, 0}, {0, 0, PI / 2}, 36)); for (int k = 0; k < 7; k++) { double a = k * 2 * PI / 7; s->add(box({0.004, 0.046, 0.012}, {0.184, std::cos(a) * 0.024, std::sin(a) * 0.024}, alu, {.rot = {a, 0, 0.3}})); } s->add(bar({0.07, 0.10, -0.03}, {0.07, 0.12, 0.12}, 0.055, alu, true)); s->add(cyl(0.05, 0.08, dark, {0, 0, 0}, {0, 0, PI / 2})); s->add(mesh(torusGeo(0.068, 0.038, 16, 40), hot, {-0.07, 0, 0}, euler(0, PI / 2, 0))); s->add(cyl(0.07, 0.08, hot, {-0.07, 0, 0}, {0, 0, PI / 2}, 36)); return bake(s); }
/** A radiator w wide and h tall, thin along x: fins, frame, two caps. */
inline N radiator(double w, double h) { N s = group(); Mat al = L("#8f98ac", 0, 0.40, 0.3), fin = L("#59627a", 0, 0.5, 0.2), dk = L("#23252f"); s->add(box({0.07, h, w}, {0, 0, 0}, fin)); for (int q : {-1, 1}) { s->add(box({0.10, h + 0.04, 0.06}, {0, 0, q * w / 2}, al, {.r = 0.015})); s->add(box({0.09, 0.035, w}, {0, q * h / 2, 0}, al, {.r = 0.01})); } int n = (int)(h / 0.035); for (int i = 1; i < n; i++) s->add(box({0.082, 0.007, w - 0.05}, {0, -h / 2 + i * h / n, 0}, al)); s->add(bar({0, h / 2 - 0.05, -w / 2}, {0, h / 2 - 0.05, -w / 2 - 0.10}, 0.05, dk, true)); s->add(bar({0, -h / 2 + 0.05, w / 2}, {0, -h / 2 + 0.05, w / 2 + 0.10}, 0.05, dk, true)); return bake(s); }

// ------------------------------------------------------------------ driving on the ring. dist = metres since the start angle; the lane is `off` metres outside the middle of the road
inline void circle(World& w, std::shared_ptr<Supra> c, double a0, std::function<double(double)> dist, double off = 0, double lamps = 1) {
  w.add(c->node); w.tick([=](double t, World& q) { double d = dist(t), a = a0 - d / RR; vec3 p = onRing(a, off) + vec3{0, 0.004 * std::sin(d * 0.5), 0}; c->node->pos = p; c->node->rot = euler(0, -a + PI / 2, 0); c->roll(d); c->headlights(lamps); q.nearShadow = {p + vec3{0, 0.5, 0}, 13}; q.farShadow = {p, 220, 200}; });
}
