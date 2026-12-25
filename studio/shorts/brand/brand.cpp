// Channel pictures: the profile photo and the banner. Same actor, same car, same light as the films.
// Drawn mirrored like the motorway shots; brand.py flips them. Needs the engine options --w and --h.
#include "../smokey/smokey.cpp"
namespace {
/** Banknotes and coins in the air. */
void money(World& w, int n, vec3 lo, vec3 hi, double size, unsigned seed) {
  rng r(seed); std::vector<Put> a, b, c; for (int i = 0; i < n; i++) { vec3 p{lerp(lo.x, hi.x, r()), lerp(lo.y, hi.y, r()), lerp(lo.z, hi.z, r())}; Put q{p, size * (0.8 + 0.5 * r()), r() * 6, (r() - 0.5) * 2.4}; if (i % 3 == 2) c.push_back(q); else { a.push_back(q); b.push_back(q); } }
  w.add(many(boxGeo(0.3, 0.012, 0.15), surf("#1f9d4c"), a, false)); w.add(many(boxGeo(0.1, 0.02, 0.1), surf("#bff0b4"), b, false)); w.add(many(cylinderGeo(0.07, 0.07, 0.025, 20), surf("#ffc51e", {.rough = 0.3, .env = 0.3}), c, false));
}
W avatarShot() {
  auto w = std::make_shared<World>("cityDay"); Look& L = w->look; L.face.cast = "#ffffff"; L.face.key = "#ffffff"; L.face.amt = 1; L.veil = 0; L.haze = 0; w->sun({0.75, 0.75, 0.8});
  Tex rays = tex(1400, 1400, [](Canvas& c) { c.fillStyle("#f05a00"); c.fillRect(0, 0, 1400, 1400); c.fillStyle("#ffa200"); for (int i = 0; i < 14; i++) { double a = i * 2 * PI / 14, b = a + PI / 14; c.beginPath(); c.moveTo(700, 700); c.lineTo(700 + 1100 * std::cos(a), 700 + 1100 * std::sin(a)); c.lineTo(700 + 1100 * std::cos(b), 700 + 1100 * std::sin(b)); c.closePath(); c.fill(); } });
  w->add(decal(rays, 4.4, 4.4, {0, 1.49, -0.7}, {}));
  auto a = person(*w, "smokey", {0, 0, 0}); a->key({.t = 0, .dur = 0, .face = "mean", .pose = "hipsHands", .tilt = -6}); a->live(*w); w->nearShadow = {{0, 1.2, 0}, 5};
  w->camera = [](double, Camera& m) { m.pos = {0.02, 1.49, 1.75}; m.lookAt({-0.02, 1.49, 0}); m.fov = 31; }; return w;
}
W bannerShot() {
  auto w = night(0.35); Look& L = w->look; L.sky = {"#2a2bb8", "#b03ac8", "#ff8a3c"}; L.expo = 1.55; L.fogCol = "#8a4fb8"; auto c = goldCar(*w); c->put(0, 0, HARD, 0); traffic(*w, -60, 0);
  auto s = person(*w, "smokey", {3.0, 0, HARD - 1.35}, PI / 2 + 0.3); s->key({.t = 0, .dur = 0, .face = "mean", .pose = "hipsHands", .tilt = -5}); s->live(*w);
  // the chase behind him, and everybody who has a part in it
  for (vec3 at : {vec3{-1.6, 0, 1.9}, vec3{-7.5, 0, -1.4}, vec3{-9.5, 0, 3.2}}) { Mat l, r; N p = policeCar(l, r); l->s.emit = 2.6; r->col = hex("#ff2a3c"); r->s.emit = 2.6; p->pos = at; p->add(box({0.06, 0.14, 0.4}, {2.3, 0.72, -0.6}, surf("#ffffff", {.emit = 1.4, .local = true}))); p->add(box({0.06, 0.14, 0.4}, {2.3, 0.72, 0.6}, surf("#ffffff", {.emit = 1.4, .local = true}))); w->add(p); }
  struct Who { const char* n; vec3 at; const char* face; const char* pose; double yaw, tilt; };
  for (const Who& q : {Who{"cop", {2.7, 0, 2.4}, "angry", "point", 0.3, 5}, Who{"ivy", {1.9, 0, 1.25}, "shock", "armsUp", 0.2, -4}, Who{"leo", {1.2, 0, 0.1}, "laugh", "armsUp", 0.2, 5}, Who{"max", {0.4, 0, -0.9}, "cheerful", "star", 0.2, -5}, Who{"prince", {3.0, 0, 7.05}, "happy", "armsUp", -0.3, 5}, Who{"gus", {-0.4, 0, 7.75}, "shock", "armsUp", -0.2, -5}}) { auto p = person(*w, q.n, q.at, PI / 2); p->key({.t = 0, .dur = 0, .face = q.face, .pose = q.pose, .yaw = q.yaw, .tilt = q.tilt}); p->live(*w); }
  // neon town
  struct Sign { const char *bg, *fg, *a, *b; vec3 at; double k; };
  for (const Sign& q : {Sign{"#e0218a", "#fff3a0", "RAMEN", "OPEN 24H", {-11, 5.2, -5.2}, 1.2}, Sign{"#00a8c8", "#ffffff", "ARCADE", "FREE PLAY", {-14, 8.2, 0.6}, 1.25}, Sign{"#d8281e", "#ffe46a", "HOTEL", "NO COPS", {-9, 5.7, 10.2}, 1.0}, Sign{"#6a35d8", "#7dffe0", "GARAGE", "FAST CARS", {-13, 6.6, 17.6}, 1.0}, Sign{"#ff7a00", "#ffffff", "PAWN", "CASH NOW", {-13, 2.6, -1.4}, 0.8}, Sign{"#e0218a", "#fff3a0", "SUSHI", "FRESH-ISH", {-3.2, 2.36, 7.75}, 0.42}, Sign{"#14a05a", "#fff3a0", "TAXI", "CHEAP", {-15, 8.6, 7.4}, 0.95}}) { double W0 = 4.4 * q.k, H0 = 2.1 * q.k; w->add(box({0.3, H0 + 0.35, W0 + 0.35}, q.at - vec3{0.2, 0, 0}, surf("#1b1838"))); w->add(bar({q.at.x - 0.3, 0, q.at.z}, {q.at.x - 0.3, q.at.y, q.at.z}, 0.3, surf("#241f44"))); w->add(decal(letters(900, 430, q.bg, q.fg, {{q.a, 170}, {q.b, 112}}, true), W0, H0, q.at, {.rot = {0, PI / 2, 0}, .emit = 0.3})); }
  // fireworks
  const char* fc[] = {"#ffd23c", "#ff4fa0", "#4fe0ff", "#8dff6a", "#ff7a3c"}; const vec3 fa[] = {{-45, 26, -18}, {-45, 31, 0}, {-45, 24, 13}, {-45, 32, 26}, {-45, 21, 34}}; for (int f = 0; f < 5; f++) { Mat m = surf(fc[f], {.emit = 2.6, .fog = false}); rng r(f + 3); for (int i = 0; i < 26; i++) { double a = i * 2 * PI / 26, q = (i % 2 ? 5.2 : 3.4) + r(); vec3 d{0, std::sin(a), std::cos(a)}; w->add(bar(fa[f] + d * (q * 0.35), fa[f] + d * q, 0.17, m)); w->add(box({0.3, 0.3, 0.3}, fa[f] + d * (q + 0.5), m)); } }
  money(*w, 70, {-3, 0.2, -2}, {3.2, 4.6, 10}, 1.0, 8); money(*w, 26, {3.6, 0.35, 2.2}, {4.6, 0.85, 7}, 0.7, 9); money(*w, 26, {3.4, 2.05, 2}, {4.6, 2.7, 7}, 0.7, 4);
  money(*w, 16, {0.5, 1.75, 4.9}, {2.6, 2.25, 6.6}, 0.6, 12); auto l = std::make_shared<Star>(6, true, "#fff3cf"); w->add(l->node); w->lateTick([=](double, World& q) { l->show(1, {2.35, 0.7, HARD + 0.62}, 1.5, q, 0.2); });
  w->tick([=](double, World& q) { c->headlights(1); lampsAt(q, 0, HARD, 1); q.lamps.push_back({{4.6, 2.3, HARD - 2.2}, hex("#ffdca8"), 1.5, 5}); q.lamps.push_back({{0.6, 2.2, 0.6}, hex("#ff2a4c"), 1.6, 4}); q.lamps.push_back({{0.8, 2.2, 3.1}, hex("#2f6bff"), 1.8, 4}); });
  w->camera = [](double, Camera& m) { m.pos = {6.75, 1.36, HARD - 1.95}; m.lookAt({3.0, 1.42, HARD - 1.8}); m.fov = 46; }; return w;
}
}  // namespace
RK_SCENE(brand) { return joinShots({{"avatar", 1, avatarShot}, {"banner", 1, bannerShot}}); }
