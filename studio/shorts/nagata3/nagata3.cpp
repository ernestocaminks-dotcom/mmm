// "The Apology at 222 mph". Smokey Nagata, part 3 of 3. Every shot is cut to the words of the voice (nagata3_timing.txt).
// Script: vault/Episodes/Nagata 3/Nagata 3 Script.md. Signs that must stay sharp are laid on by make.py; here only what belongs to a thing: board, bars, gauge, folder.
#include "nagata3_sets.h"
namespace {
constexpr double A0 = 1.35, FAST = 72;   // metres a second on screen. A look, not a claim
void cabinLight(World& q, const mat4& m, double warm = 1, double blue = 1) { q.lamps.clear(); q.lamps.push_back({m.point({1.05, 1.55, 0.55}), hex("#ffcf98"), 0.42 * warm, 3}); q.lamps.push_back({m.point({0.35, 1.35, -1.15}), hex("#7f9dff"), 0.42 * blue, 3}); }
std::shared_ptr<Actor> sit(World& w, Cabin& c, const std::string& who) { auto a = w.keep(std::make_shared<Actor>(who, ActorOpt{.at = c.hipR + vec3{0, 0.05, 0}, .base = PI / 2, .turn = 1, .seated = true, .h = 0.70, .chair = true})); c.node->add(a->node); return a; }
void fists(Cabin& c) { Mat sk = L("#f3bd86", 0.10, 0.85); for (int q : {-1, 1}) { N g = group(); for (int i = 0; i < 4; i++) { double y = 0.030 - i * 0.021; g->add(bar({0.020, y, q * 0.030}, {0.026, y - 0.002, -q * 0.016}, 0.0215, sk, true)); } g->add(bar({0.004, 0.036, -q * 0.004}, {0.014, 0.066, -q * 0.026}, 0.021, sk, true)); g->pos = {0.006, 0.010, q * 0.170}; g->rot = euler(q * 0.14, 0, 0); c.wheel->add(g); } }
W ringDawn(double a0 = A0) { auto w = dawnRing(a0); w->sun({0.62, 0.30, 0.55}); return w; }

// ================================================================== 1. at speed, from the first frame
void dashCam(Camera& m, const mat4& q, double t) { double k = smoothstep(-0.2, 1.6, t); m.pos = q.point({lerp(6.0, 3.9, k), lerp(0.42, 0.60, k), lerp(1.7, 2.9, k)}) + rumble(t, 0.6) * 0.5; m.lookAt(q.point({lerp(0.6, 0.3, k), 1.15, -0.1}), lerp(0.10, -0.02, k)); m.fov = 62; }
W dashShot() { auto w = ringDawn(); auto c = w->keep(v12()); circle(*w, c, A0, [](double t) { return 40 + 1.25 * FAST * t; }); w->camera = [=](double t, Camera& m) { dashCam(m, c->node->matrix(), t); }; return w; }
// the man at the wheel. eyes = he looks at the gauge and back
W atWheel(double d0, bool eyes) {
  auto w = ringDawn(); auto c = w->keep(cabin({.low = true, .paint = "#a8741a"})); c->wheelAt.y = 0.75; c->wheel->pos = c->wheelAt; c->rear->visible = false; fists(*c); w->add(c->node); auto a = sit(*w, *c, "nagata_98"); const vec3 G = c->wheelAt;
  a->key({.t = 0, .dur = 0, .face = eyes ? "deadpan" : "stern", .pose = "driveFrontTense", .gaze = vec2{0, 0}, .gripL = G + vec3{0.01, 0.02, 0.170}, .gripR = G + vec3{0.01, 0.02, -0.170}});
  if (eyes) { a->key({.t = 0.16, .dur = 0.07, .gaze = vec2{-0.9, 0.55}}).key({.t = 0.62, .dur = 0.10, .face = "notice"}).key({.t = 1.05, .dur = 0.08, .face = "stern", .gaze = vec2{0, 0}, .squeeze = 1.}); a->blink({1.0}); } else { a->key({.t = 0.9, .dur = 0.12, .face = "deadpan", .squeeze = 1.}).key({.t = 1.4, .dur = 0.12, .face = "stern"}); a->blink({0.85}); } a->live(*w);
  w->tick([=](double t, World& q) { double d = d0 + FAST * t, r = A0 - d / RR; vec3 p = onRing(r) + vec3{0, 0.004 * std::sin(d * 0.5), 0}; c->node->pos = p; c->node->rot = euler(0, -r + PI / 2, 0); c->wheel->rot = euler(0.03 * std::sin(6 * t) + 0.05, 0, 0); cabinLight(q, c->node->matrix(), 1.7, 0.9); if (eyes) q.lamps.push_back({c->node->matrix().point({0.40, 1.02, -0.05}), hex("#ff3a24"), 0.10, 1.6}); q.nearShadow = {p + vec3{0, 0.8, 0}, 4}; q.farShadow = {p, 220, 200}; });
  w->camera = [=](double t, Camera& m) { mat4 q = c->node->matrix(); double k = smoothstep(0, 2.1, t); m.pos = q.point({(eyes ? 1.02 : 1.14) - 0.12 * k, eyes ? 1.10 : 1.12, 0.26 + 0.05 * k}) + rumble(t, 0.5) * 0.22; m.lookAt(q.point({-0.10, eyes ? 0.97 : 0.93, 0.385}), 0.02); m.fov = eyes ? 56 : 62; m.near = 0.03; }; return w;
}
W wheelShot() { return atWheel(250, false); }
W eyesShot() { return atWheel(900, true); }

// ================================================================== 2. the apology. One place, used again when the question is answered
struct Scene { W w; std::shared_ptr<Actor> n; std::shared_ptr<Board> b; std::shared_ptr<Supra> c; };
Scene apology(bool crew = true, double right = 1.30) {
  Scene s; s.w = apron(); World& w = *s.w; s.c = w.keep(v12()); s.c->node->pos = {-1.05, 0, -2.35}; s.c->node->rot = euler(0, -0.62, 0); w.add(s.c->node); s.c->headlights(0.15);
  s.b = w.keep(board()); s.b->node->pos = {1.22, 1.35, -4.6}; s.b->node->rot = euler(0, -0.10, 0); w.add(s.b->node);
  s.n = person(w, "nagata_98", {0.10, 0, 0.10}, 0); if (crew) { struct M { const char* who; vec3 p; double yaw; }; for (auto& m : {M{"worker_a", {-1.08, 0, 0.55}, 1.35}, M{"worker_c", {right, 0, 0.50}, -1.35}}) { auto a = person(w, m.who, m.p, m.yaw > 0 ? 0.9 : -0.9, 1, 0.2); a->key({.t = 0, .dur = 0, .face = "deadpan", .pose = "relaxed", .gaze = vec2{m.yaw > 0 ? 0.9 : -0.9, 0}, .yaw = m.yaw}); a->live(w); } }
  return s;
}
constexpr double PX = 0.10;
void palms(Actor& a, double t, double nod) { a.key({.t = t, .dur = 0.18, .face = "sad", .gaze = vec2{0, 0.35}, .pitch = nod, .gripL = vec3{PX - 0.018, 1.03, 0.30}, .gripR = vec3{PX + 0.018, 1.03, 0.30}}); }
W sorryShot() {
  auto s = apology(true, 1.45); auto& a = *s.n; a.key({.t = 0, .dur = 0, .face = "deadpan", .pose = "relaxed", .gaze = vec2{0, 0}, .gripL = vec3{PX - 0.018, 1.00, 0.30}, .gripR = vec3{PX + 0.018, 1.00, 0.30}}); palms(a, 1.05, 0.30); a.key({.t = 1.75, .dur = 0.25, .pitch = 0.05, .gaze = vec2{0, 0}}); a.blink({0.7}); a.live(*s.w);
  s.w->camera = [](double t, Camera& m) { double k = smoothstep(-0.2, 2.2, t); m.pos = {0.35 - 0.22 * k, 1.42, 4.6 - 0.75 * k}; m.lookAt({0.12, 1.78 - 0.08 * k, -1.0}, 0); m.fov = 62; }; return s.w;
}
W againShot() {
  auto s = apology(); auto& a = *s.n; a.key({.t = 0, .dur = 0, .face = "sad", .pose = "relaxed", .gaze = vec2{0, 0}, .gripL = vec3{PX - 0.018, 1.03, 0.30}, .gripR = vec3{PX + 0.018, 1.03, 0.30}}); palms(a, 0.12, 0.34); a.key({.t = 0.50, .dur = 0.16, .pitch = 0.02, .gaze = vec2{-0.6, 0}}); palms(a, 0.86, 0.34); a.key({.t = 1.28, .dur = 0.18, .pitch = 0.04, .gaze = vec2{0.6, 0}}); a.live(*s.w);
  s.w->camera = [](double t, Camera& m) { m.pos = {-0.30 + 0.16 * t, 1.52, 2.45 - 0.16 * t}; m.lookAt({0.10, 1.56, -0.4}, 0.03); m.fov = 56; }; return s.w;
}
// ================================================================== 3. who he is: the face, a blue light, the other gold car
W whoShot() {
  auto w = night(); w->look.expo *= 1.05; auto c = w->keep(supra()); c->node->pos = {1.5, 0, -8.2}; c->node->rot = euler(0, -0.55, 0); w->add(c->node); c->headlights(0.8); auto a = person(*w, "nagata_98", {0, 0, -5.2}, 0); a->key({.t = 0, .dur = 0, .face = "deadpan", .pose = "relaxed", .gaze = vec2{0, 0}}).key({.t = 0.55, .dur = 0.09, .gaze = vec2{0.9, 0}}); a->blink({0.5}); a->live(*w);
  w->tick([=](double t, World& q) { double f = std::fmod(t * 4.6, 1.), k = smoothstep(0.1, 0.5, t); q.lamps = {{{-1.6, 2.2, -3.6}, hex("#ffd2a0"), 1.1, 5}, {{f < 0.5 ? -2.2 : 2.2, 2.0, -4.0}, hex("#2f6bff"), 2.6 * k, 7}, {{2.2, 2.4, -5.6}, hex("#ffe0b0"), 2.2, 7}}; q.nearShadow = {{0, 0.9, -6}, 8}; });
  w->camera = [](double t, Camera& m) { m.pos = {0.10 - 0.10 * t, 1.55, -2.55 - 0.14 * t}; m.lookAt({0.10, 1.62, -6}, 0.02); m.fov = 60; }; return w;
}
W arrestShot() {
  auto w = night(); auto c = w->keep(supra()); const double Z = -8.7; w->add(c->node); c->node->pos = {200, 0, Z}; std::vector<std::shared_ptr<Police>> p; for (int i = 0; i < 2; i++) { p.push_back(w->keep(police())); w->add(p[i]->node); }
  w->tick([=](double t, World& q) { c->headlights(1); q.lamps = {{{205.4, 0.8, Z}, hex("#fff0c8"), 2.0, 10}, {{196.8, 0.7, Z}, hex("#ff3a26"), 0.9, 5}}; for (int i = 0; i < 2; i++) { double u = clamp((t + 0.35 - 0.25 * i) / (1.15)), k = 1 - (1 - u) * (1 - u); p[i]->node->pos = {i ? lerp(178, 206.8, k) : lerp(172, 193.6, k), 0, i ? lerp(LANE, Z + 1.6, smoothstep(0.5, 1, k)) : lerp(LANE, Z, smoothstep(0.35, 0.95, k))}; p[i]->node->rot = euler(0, i ? -0.45 * smoothstep(0.6, 1, k) : 0, 0); p[i]->flash(t + i * 0.13); double f = std::fmod((t + i * 0.13) * 4.6, 1.); q.lamps.push_back({p[i]->node->pos + vec3{-0.2, 2.1, f < 0.5 ? -0.7 : 0.7}, hex("#2f6bff"), 2.0, 11}); } q.nearShadow = {{200, 0.5, Z}, 18}; });
  w->camera = [=](double t, Camera& m) { double k = smoothstep(0, 2.2, t); m.pos = {210.5 - 0.7 * k, 1.7 + 0.9 * k, -4.0 + 0.8 * k}; m.lookAt({201.2, 1.35, Z + 0.4}, 0.02); m.fov = 62; }; return w;
}
// ================================================================== 4. the ring at sunrise and the other car
W trackShot() {
  auto w = std::make_shared<World>("golden"); w->sun({0.55, 0.38, 0.5}); breathe(*w, {.place = "field", .strength = 0.5}); w->look.bloom *= 0.4; w->look.expo *= 0.86; w->cine = {.micro = 0.6, .top = 0}; constexpr double R = 200; N s = group(); s->add(box({6000, 1, 6000}, {0, -0.6, 0}, surf("#9a8f4e", {.pattern = Pat::Grass}))); Mat road = surf("#3b4058", {.pattern = Pat::Asphalt}), wh = surf("#f6f2e4", {.emit = 0.25}), edge = surf("#c9b27c"); auto ring = [&](double a, double b, double y, Mat m) { s->add(mesh(ringGeo(a, b, 256), m, {0, y, 0}, euler(-PI / 2, 0, 0))); }; ring(R - 17, R + 21, 0.4, edge); ring(R - 11, R + 13, 1.0, road); for (double q : {-10.6, 12.6}) ring(R + q - 0.4, R + q + 0.4, 1.5, wh); std::vector<Put> dash; for (int k = 0; k < 3; k++) for (int i = 0; i < 180; i++) { double a = i * 2 * PI / 180, rr = R - 5 + k * 6; dash.push_back({{std::cos(a) * rr, 1.5, std::sin(a) * rr}, 1, -a + PI / 2}); } s->add(many(boxGeo(2.6, 0.02, 0.35), wh, dash, false));
  rng r(4); std::vector<Put> tr; Mat f1 = surf("#7f8a3e", {.pattern = Pat::Grass}), f2 = surf("#c29a4a", {.pattern = Pat::Grass}), f3 = surf("#5f7a3e", {.pattern = Pat::Grass}); for (int i = 0; i < 90; i++) { double x = -620 + r() * 1240, z = -700 + r() * 1100, d = std::hypot(x, z); if (std::fabs(d - R) < 62) continue; s->add(box({50 + r() * 50, 0.1, 40 + r() * 40}, {x, -0.06 + 0.0005 * i, z}, i % 3 ? i % 2 ? f1 : f2 : f3, {.rot = {0, 0.2, 0}})); } for (int i = 0; i < 700; i++) { double x = -620 + r() * 1240, z = -700 + r() * 1100; if (std::fabs(std::hypot(x, z) - R) < 26) continue; tr.push_back({{x, 1.6, z}, 1.8 + r() * 2.2}); } s->add(many(icoGeo(1, 1), surf("#4c6a3a"), tr)); s->add(box({6000, 1, 1400}, {0, -0.45, -1500}, surf("#4f8ac0", {.rough = 0.3, .env = 0.3}))); w->add(bake(s));
  auto c = w->keep(v12()); c->node->scl = {3, 3, 3}; w->add(c->node); auto ang = [](double t) { return 1.36 - 0.30 * t; }; w->tick([=](double t, World& q) { double a = ang(t); c->node->pos = {std::cos(a) * (R + 1), 1.0, std::sin(a) * (R + 1)}; c->node->rot = euler(0, -a + PI / 2, 0); c->roll(a * R / 3); c->headlights(1); double k = smoothstep(0.35, 1.5, t); q.nearShadow = {k > 0.5 ? vec3{0, 0, 0} : c->node->pos, lerp(30, 460, k), 400}; q.farShadow = {{0, 0, 0}, 1300, 900}; });
  w->camera = [=](double t, Camera& m) { double a = ang(t), k = smoothstep(0.25, 1.80, t); vec3 p{std::cos(a) * (R + 1), 0, std::sin(a) * (R + 1)}; double j = smoothstep(0.30, 1.0, k); m.pos = {lerp(p.x + 17, 0, j), lerp(11, 780, k * k), lerp(p.z + 26, 215, j)}; vec3 l{lerp(p.x, 0, j), 4 * (1 - j), lerp(p.z - 6, 25, j)}; m.near = 4; m.lookAt(l, 0); m.fov = 52; m.far = 5000; }; return w;
}
// ================================================================== 5. a limousine's engine
struct Swap { W w; std::shared_ptr<OldCar> l; std::shared_ptr<Supra> s; N m, ch; };
constexpr double LX = -1.32, SX = 1.36;
Swap swap() {
  Swap g; g.w = hall(); World& w = *g.w; g.l = w.keep(oldCar(true, false, "#12141d", true)); g.l->node->scl = {1.32, 1.10, 1.12}; g.l->node->pos = {LX, 0, -1.0}; g.l->node->rot = euler(0, -PI / 2, 0); g.l->open(1.0); w.add(g.l->node);
  g.s = w.keep(v12(true)); g.s->node->pos = {SX, 0, -0.75}; g.s->node->rot = euler(0, -PI / 2, 0); g.s->hood->rot = euler(0, 0, 1.0); w.add(g.s->node); g.s->headlights(0.1); g.m = group({v12motor()}); g.m->scl = {1.25, 1.25, 1.25}; g.m->dynamic = true; w.add(g.m); Mat st = L("#c9ced8", 0, 0.35, 0.4); g.ch = group(); for (int i = 0; i < 60; i++) { N k = mesh(torusGeo(0.030, 0.008, 8, 18), st, {0, 0.42 + i * 0.052, 0}, euler(0, i % 2 ? PI / 2 : 0, 0)); k->scl = {1, 1.25, 1}; g.ch->add(k); } for (int q : {-1, 1}) g.ch->add(bar({0, 0.42, 0}, {0, 0.20, q * 0.30}, 0.014, st, true)); g.ch = group({bake(g.ch)}); g.ch->dynamic = true; w.add(g.ch); return g;
}
const vec3 INL{LX, 0.98, 0.62}, INS{SX, 0.88, 0.72};
W liftShot() {
  auto g = swap(); N m = g.m, ch = g.ch; auto path = [](double t) { return along({{0.10, INL}, {0.75, INL + vec3{0, 1.15, 0.05}}, {1.75, {0.25, 2.25, 0.80}}}, t); };
  g.w->tick([=](double t, World& q) { vec3 p = path(t); m->pos = p; double sw = 0.07 * std::sin(5 * t); m->rot = euler(0, -PI / 2, 0) * euler(0, 0, sw); ch->pos = p; ch->rot = euler(0, -PI / 2, 0); q.lamps = {{{-2.4, 3.0, 2.6}, hex("#ffca86"), 4.2, 10}, {{3.0, 2.8, 1.8}, hex("#6f8cff"), 4.0, 10}, {{0, 3.6, -3.4}, hex("#ff9a4a"), 5.0, 10}}; q.nearShadow = {{0, 1, 0}, 8}; });
  g.w->camera = [=](double t, Camera& c) { vec3 p = path(t); double k = smoothstep(0.2, 1.9, t); c.pos = {lerp(-1.05, 0.0, k), 2.15 + 0.15 * k, 4.7 - 0.1 * k}; c.lookAt({lerp(-1.15, -0.30, k), lerp(1.20, 1.55, k), 0}, 0.02); c.fov = 64; (void)p; }; return g.w;
}
W dropShot() {
  auto g = swap(); N m = g.m, ch = g.ch; const double HIT = 0.42; g.w->tick([=](double t, World& q) { double u = clamp((t + 0.10) / (HIT + 0.10)), h = t > HIT ? std::exp(-9 * (t - HIT)) * std::sin(40 * (t - HIT)) : 0; vec3 p = INS + vec3{0, 1.35 * (1 - u * u) + 0.020 * h, 0}; m->pos = p; m->rot = euler(0, -PI / 2, 0); ch->pos = p + vec3{0, t > HIT ? 1.6 * (t - HIT) : 0, 0}; g.s->node->pos.y = -0.03 * std::fabs(h); q.lamps = {{{-1.0, 3.0, 2.6}, hex("#ffca86"), 2.8, 7}, {{3.4, 2.4, 1.8}, hex("#6f8cff"), 3.0, 7}, {{1.2, 3.2, -2.4}, hex("#ff9a4a"), 2.4, 7}}; q.nearShadow = {{1.2, 1, 0}, 6}; });
  g.w->camera = [=](double t, Camera& c) { double h = t > HIT ? std::exp(-8 * (t - HIT)) * std::sin(46 * (t - HIT)) : 0; c.pos = {0.72, 1.95 + 0.02 * h, 3.15}; c.lookAt({SX - 0.05, 0.98 + 0.015 * h, 0.55}, -0.03); c.fov = 54; }; return g.w;
}
W turbosShot() {
  auto w = hall(); N m = v12motor(); m->pos = {0, 1.0, 0}; m->rot = euler(0, -PI / 2 + 0.05, 0); w->add(m); w->add(box({1.6, 0.10, 1.5}, {0, 0.62, 0}, L("#4a5070", 0, 0.5, 0.15), {.r = 0.02})); std::array<N, 2> t2; for (int i = 0; i < 2; i++) { t2[i] = group({turbo()}); t2[i]->scl = {1.45, 1.45, 1.45}; t2[i]->dynamic = true; w->add(t2[i]); }
  w->tick([=](double t, World& q) { for (int i = 0; i < 2; i++) { double hit = i ? 0.62 : 0.28, u = clamp((t - hit + 0.24) / 0.24), k = u * u, h = t > hit ? std::exp(-12 * (t - hit)) * std::sin(50 * (t - hit)) : 0; int s = i ? 1 : -1; t2[i]->pos = {s * (0.40 + 0.95 * (1 - k) + 0.015 * h), 0.98, 0.30}; t2[i]->rot = euler(0, -PI / 2, 0) * euler(2.2 * (1 - k) * s, 0, 0); t2[i]->visible = u > 0; } double a = std::exp(-7 * std::max(0., t - 0.28)) * (t > 0.28), b = std::exp(-7 * std::max(0., t - 0.62)) * (t > 0.62); q.lamps = {{{-1.4, 2.4, 1.8}, hex("#ffca86"), 0.75 + 0.5 * a, 5}, {{1.7, 2.1, 1.6}, hex("#7f9dff"), 0.8 + 0.5 * b, 5}, {{0, 3.0, -3.6}, hex("#ff9a4a"), 3.0, 8}}; q.nearShadow = {{0, 0.9, 0}, 3}; });
  w->camera = [](double t, Camera& c) { double h = 0; for (double q : {0.28, 0.62}) if (t > q) h += std::exp(-10 * (t - q)) * std::sin(55 * (t - q)); c.pos = {0.10 - 0.10 * t, 1.50 + 0.008 * h, 2.75 - 0.16 * t}; c.lookAt({0, 1.07, 0.1}, 0.02); c.fov = 50; }; return w;
}
// ================================================================== 6. two radiators
W radrearShot() {
  auto w = hall(); auto c = w->keep(v12()); c->node->rot = euler(0, 0, 0); w->add(c->node); N r = group({radiator(0.95, 0.46)}); r->dynamic = true; w->add(r);
  w->tick([=](double t, World& q) { vec3 p = along({{0.12, {2.62, 0.55, 0}}, {0.55, {2.45, 1.62, 0}}, {1.18, {-1.9, 1.75, 0}}, {1.52, {-2.62, 0.72, 0}}}, t); double h = t > 1.52 ? std::exp(-9 * (t - 1.52)) * std::sin(40 * (t - 1.52)) : 0; r->pos = p + vec3{0.015 * h, 0, 0}; r->rot = euler(0, -0.75 * std::sin(PI * clamp((t - 0.12) / 1.4)), 0) * euler(0, 0, 0.35 * std::sin(PI * clamp((t - 0.12) / 1.4))); double x = p.x; q.lamps = {{{x * 0.6, 2.9, 2.4}, hex("#ffca86"), 3.0, 7}, {{-3.0, 2.2, 2.2}, hex("#6f8cff"), 2.8, 8}, {{0, 3.2, -2.6}, hex("#ff9a4a"), 2.6, 7}}; q.nearShadow = {{0, 0.8, 0}, 8}; });
  w->camera = [](double t, Camera& m) { double k = smoothstep(0.25, 1.6, t); m.pos = {lerp(2.9, -3.1, k), 1.55, lerp(3.9, 3.5, k)}; m.lookAt({lerp(1.75, -1.75, k), 1.06, 0}, lerp(0.02, -0.02, k)); m.fov = 70; }; return w;
}
W radfrontShot() {
  auto w = hall(); auto c = w->keep(v12()); c->node->rot = euler(0, -PI / 2, 0); w->add(c->node); N r = group({radiator(0.50, 0.13)}); r->dynamic = true; w->add(r); const double HIT = 0.95;
  w->tick([=](double t, World& q) { double u = smoothstep(0.05, HIT, t), k = u * u; double h = t > HIT ? std::exp(-9 * (t - HIT)) * std::sin(42 * (t - HIT)) : 0; r->rot = euler(0, -PI / 2, 0) * euler(0, 0, 0.5 * (1 - k)); r->pos = {lerp(-0.62, 0, u), lerp(1.10, 0.39, k), lerp(3.35, 2.31, k) + 0.010 * h}; c->headlights(t < 1.22 ? 0 : t < 1.28 ? 1.2 : t < 1.33 ? 0.4 : 1); double l = t < 1.22 ? 0 : 1; q.lamps = {{{-2.4, 2.4, 4.0}, hex("#ffca86"), 2.6, 7}, {{2.6, 2.2, 3.6}, hex("#6f8cff"), 2.6, 7}, {{0, 0.7, 3.6}, hex("#fff0c8"), 0.7 * l, 4}}; q.nearShadow = {{0, 0.7, 1.4}, 6}; });
  w->camera = [](double t, Camera& m) { m.pos = {-0.55 + 0.20 * t, 1.05, 5.3 - 0.30 * t}; m.lookAt({-0.02, 0.52, 1.6}, 0.02); m.fov = 50; }; return w;
}
// ================================================================== 7. heat
W streakShot() {
  auto w = ringDawn(); auto c = w->keep(v12()); circle(*w, c, A0, [](double t) { return 60 + 1.35 * FAST * t; }); w->camera = [=](double t, Camera& m) { mat4 q = c->node->matrix(); double k = smoothstep(0, 1.7, t); m.pos = q.point({lerp(-19, 3.5, k), lerp(11.5, 4.2, k), lerp(9.0, 6.2, k)}); m.lookAt(q.point({lerp(9, 0.4, k), 0.6, lerp(-2, 0, k)}), 0.05 * (1 - k)); m.fov = 58; }; return w;
}
W shimmerShot() {
  auto w = ringDawn(); auto c = w->keep(v12()); circle(*w, c, A0, [](double t) { return 320 + 1.25 * FAST * t; }); w->tick([=](double t, World& q) { q.lamps = {{c->node->matrix().point({1.7, 1.15, 0.2}), hex("#ff5a2a"), 1.3 * smoothstep(0.35, 1.3, t), 2.6}}; });
  w->camera = [=](double t, Camera& m) { mat4 q = c->node->matrix(); double k = smoothstep(0, 1.8, t); m.pos = q.point({lerp(4.0, 3.1, k), lerp(0.95, 1.25, k), lerp(3.7, 2.6, k)}) + rumble(t, 0.6) * 0.45; m.lookAt(q.point({lerp(0.5, 1.0, k), 1.12, 0}), -0.03); m.fov = 58; }; return w;
}
W needleShot() {
  auto w = ringDawn(); auto c = w->keep(cabin({.roof = false, .seats = false, .paint = "#a8741a"})); w->add(c->node); auto x = [](double t) { return 500 + 60 * t; }; constexpr double P0 = 0.86, SP = 1.28; auto pos = [](double v) { return (v - 60) / 60.0; };   // 60 to 120 on the scale
  auto g = w->keep(dial(0.080, [=](Canvas& c) { c.fillStyle("#0d1020"); c.fillRect(0, 0, 1024, 1024); auto arc = [&](double a, double b, const char* col) { c.strokeStyle(col); c.lineWidth(64); c.beginPath(); c.arc(512, 512, 430, PI * (P0 + SP * a), PI * (P0 + SP * b)); c.stroke(); }; arc(0, 0.72, "#e8edf8"); arc(0.735, 1, "#ff3a24"); c.textAlign("center"); for (double v : {85., 107.}) { double a = PI * (P0 + SP * pos(v)); c.strokeStyle(v > 100 ? "#ffd0c4" : "#7fe0a0"); c.lineWidth(20); c.beginPath(); c.moveTo(512 + std::cos(a) * 345, 512 + std::sin(a) * 345); c.lineTo(512 + std::cos(a) * 470, 512 + std::sin(a) * 470); c.stroke(); c.fillStyle(v > 100 ? "#ff6a50" : "#7fe0a0"); c.font("ArchivoBlack-Regular", 120); { double e = a + (v > 100 ? 0.50 : -0.50); c.fillText(v > 100 ? "107" : "85", 512 + std::cos(e) * 235, 512 + std::sin(e) * 235 + 40); } } c.fillStyle("#f4f6ff"); c.font("ArchivoBlack-Regular", 92); c.fillText("WATER", 512, 790); c.font("ArchivoBlack-Regular", 84); c.fillText("°C", 512, 890); })); g->node->pos = {0.50, 1.045, 0.02}; g->node->rot = euler(0, 0, -0.10); c->node->add(g->node);
  auto ang = [=](double v) { return PI * (P0 + SP * pos(v)) - PI * 1.5; }; const double END = 1.22; w->tick([=](double t, World& q) { double d = x(t), a = A0 - d / RR; vec3 p = onRing(a) + vec3{0, 0.003 * std::sin(d * 0.5), 0}; c->node->pos = p; c->node->rot = euler(0, -a + PI / 2, 0); double u = clamp((t - 0.60) / (END - 0.60)), v = lerp(85, 107, u * u); double n = ang(v) + (t < END ? 0.010 * std::sin(47 * t) : 0.10 * std::exp(-9 * (t - END)) * std::sin(38 * (t - END))); g->needle->rot = euler(n, 0, 0); double hot = smoothstep(0.9, END, t); cabinLight(q, c->node->matrix(), 0.7 * (1 - 0.6 * hot), 0.8); q.lamps.push_back({c->node->matrix().point({0.30, 1.16, 0.15}), hex("#ff3a24"), 0.09 * hot, 1.8}); q.nearShadow = {p + vec3{0, 0.8, 0}, 5}; q.farShadow = {p, 220, 200}; });
  w->camera = [=](double t, Camera& m) { mat4 q = c->node->matrix(); double k = smoothstep(0, 1.9, t); m.pos = q.point({0.06 + 0.10 * k, 1.105, 0.00 + 0.02 * k}) + rumble(t, 0.6) * 0.10; m.lookAt(q.point({0.50, 1.030, 0.02}), -0.03); m.fov = 54; m.near = 0.02; }; return w;
}
// ================================================================== 8. he keeps trying
W passShot() {
  auto w = ringDawn(); auto c = w->keep(v12()); circle(*w, c, A0, [](double t) { return 150 + 1.6 * FAST * t; }); const double a1 = A0 - 205 / RR; w->camera = [=](double t, Camera& m) { vec3 e = onRing(a1, 5.2) + vec3{0, 0.75, 0}; m.pos = e + rumble(t, 0.7) * std::exp(-20 * (t - 0.47) * (t - 0.47)); vec3 p = c->node->matrix().point({0.4, 1.0, 0}); m.lookAt(p, 0.03); m.fov = 40; }; return w;
}
W barsShot() {
  auto w = apron(); auto b = w->keep(bars()); b->node->pos = {0, 0.35, -2.2}; w->add(b->node); auto c = w->keep(v12()); w->add(c->node); auto hit = [](int i) { return 0.18 + i * 0.27; };
  w->tick([=](double t, World& q) { int n = 0; double fl = 0; for (int i = 0; i < 5; i++) { double u = clamp((t - hit(i) + 0.05) / 0.26), k = 1 - (1 - u) * (1 - u) * (1 - u), h = std::max(0.002, (barTop(i) - 0.22) * k); b->bar[i]->scl = {1, h, 1}; b->bar[i]->pos = {-1.04 + i * 0.52, 0.22 + h / 2, 0.078}; b->m[i]->s.emit = 0.9 + 1.4 * (u > 0 ? std::exp(-5 * std::max(0., t - hit(i))) : 0) + (i == 2 ? 0.5 : 0); if (t > hit(i) - 0.10) n = i + 1; } (void)fl; double s = std::fmod(std::max(0., t - 0.02), 0.27) / 0.27; c->node->visible = n > 0 && t < 1.42; c->node->pos = {lerp(-70, 70, s), 0, -21.5}; c->roll(140 * s); c->headlights(1); q.lamps = {{{0, 2.6, 1.6}, hex("#ffd9a0"), 0.8, 5}}; });
  w->camera = [](double t, Camera& m) { m.pos = {0.30 - 0.14 * t, 1.75, 4.6 - 0.20 * t}; m.lookAt({0, 2.62, -2.2}, 0.01); m.fov = 58; }; return w;
}
// ================================================================== 9. the answer
W askShot() {
  auto s = apology(); s.b->show(1, 0, 0, 0, 222.6); auto& a = *s.n; a.key({.t = 0, .dur = 0, .face = "sad", .pose = "relaxed", .gaze = vec2{0, 0.4}, .pitch = 0.22, .gripL = vec3{PX - 0.018, 1.03, 0.30}, .gripR = vec3{PX + 0.018, 1.03, 0.30}}).key({.t = 0.55, .dur = 0.20, .pitch = 0.0, .gaze = vec2{0, 0}}); a.blink({0.5}); a.live(*s.w);
  s.w->camera = [](double t, Camera& m) { m.pos = {0.10, 1.50, 2.05 - 0.22 * t}; m.lookAt({0.10, 1.50, -0.4}, 0.0); m.fov = 54; }; return s.w;
}
W boardShot() {
  auto s = apology(); auto b = s.b; auto& a = *s.n; a.key({.t = 0, .dur = 0, .face = "sad", .pose = "relaxed", .gaze = vec2{0, 0}, .gripL = vec3{PX - 0.018, 1.03, 0.30}, .gripR = vec3{PX + 0.018, 1.03, 0.30}}); palms(a, 1.3, 0.30); a.blink({0.5}); a.live(*s.w); s.w->tick([=](double t, World&) { double k = t < 0.93 ? 0 : t < 0.99 ? 1.5 : t < 1.05 ? 0.4 : 1; b->show(1, k, 0, 0, 222.6); });
  s.w->camera = [](double t, Camera& m) { double k = smoothstep(0.1, 1.5, t); m.pos = {0.13 + 0.10 * k, 1.42 + 0.35 * k, 3.6 + 1.6 * k}; m.lookAt({0.15 + 0.10 * k, 1.75 + 0.60 * k, -1.0 - 0.6 * k}, 0); m.fov = 62; }; return s.w;
}
// ================================================================== 10. more than heat
struct Bay { W w; std::shared_ptr<Supra> c; std::shared_ptr<Actor> n; N m, r; };
Bay bay() { Bay b; b.w = apron(); World& w = *b.w; b.c = w.keep(v12(true)); b.c->node->pos = {0, 0, 0}; b.c->node->rot = euler(0, PI + 0.42, 0); w.add(b.c->node); mat4 q = b.c->node->matrix(); N m = group({v12motor()}); m->dynamic = true; b.m = m; m->pos = {1.40, 0.60, 0}; b.c->node->add(m); N r = group({radiator(0.62, 0.20)}); r->dynamic = true; b.r = r; r->pos = {2.00, 0.66, 0}; r->rot = euler(0, 0, 0.12); b.c->node->add(r); b.n = person(w, "nagata_98", {-1.20, 0, -1.45}, -0.25); w.nearShadow = {{-1, 0.8, -0.3}, 6}; (void)q; return b; }
W bayShot() {
  auto b = bay(); b.c->hood->rot = euler(0, 0, 1.05); b.n->key({.t = 0, .dur = 0, .face = "deadpan", .pose = "relaxed", .gaze = vec2{-0.7, 0.8}, .pitch = 0.25}).key({.t = 0.55, .dur = 0.10, .gaze = vec2{0.1, 0.9}}).key({.t = 1.05, .dur = 0.12, .face = "suspicious", .gaze = vec2{0.9, 0.7}}); b.n->blink({0.5}); b.n->live(*b.w); N rr = b.c->node; (void)rr;
  b.w->camera = [](double t, Camera& m) { m.pos = {-0.95 - 0.16 * t, 1.92, 2.55 - 0.16 * t}; m.lookAt({-1.72, 1.12, -0.35}, 0.02); m.fov = 60; }; return b.w;
}
W shutShot() {
  auto b = bay(); auto c = b.c; const double HIT = 0.62; c->node->rot = euler(0, PI + 0.42, 0); b.n->key({.t = 0, .dur = 0, .face = "stern", .pose = "relaxed", .gaze = vec2{0, 0.6}}).key({.t = 0.85, .dur = 0.14, .face = "deadpan", .gaze = vec2{0, 0}}); b.n->live(*b.w);
  b.w->tick([=](double t, World&) { double u = clamp((t - 0.12) / (HIT - 0.12)), h = t > HIT ? std::exp(-12 * (t - HIT)) * std::sin(45 * (t - HIT)) : 0; c->hood->rot = euler(0, 0, 1.05 * (1 - u * u) + 0.02 * std::fabs(h)); c->node->pos.y = -0.012 * std::fabs(h); double z = smoothstep(0.60, 0.88, u), f = lerp(1, 0.40, z); b.m->scl = {1, f, 1}; b.m->pos.y = 0.60 - 0.30 * (1 - f); b.r->scl = {1, f, 1}; b.r->pos.y = 0.66 - 0.12 * (1 - f);   /* flattened, so the engine stays whole until the bonnet hides it */ b.m->visible = b.r->visible = u < 1; });
  b.w->camera = cameraPath({{.t = 0, .p = {-1.20, 1.90, 2.30}, .look = vec3{-1.74, 1.14, -0.35}, .fov = 60, .creep = 0.05}, {.t = 1.0, .p = {-2.05, 1.85, 1.75}, .look = vec3{-1.38, 1.20, -0.20}, .fov = 58, .move = 0.8, .creep = 0.08, .ease = "soft"}}); return b.w;
}
// ================================================================== 11. 2013
W gtrShot() {
  auto w = ringDawn(); auto c = w->keep(gtr()); circle(*w, c, A0, [](double t) { return 60 + 1.3 * FAST * t; }); w->camera = [=](double t, Camera& m) { mat4 q = c->node->matrix(); double k = smoothstep(0.15, 1.9, t); m.pos = q.point({lerp(3.0, 5.2, k), lerp(1.62, 0.62, k), lerp(0.55, 2.7, k)}) + rumble(t, 0.6) * 0.4; m.lookAt(q.point({lerp(1.25, 0.75, k), lerp(0.80, 1.05, k), 0}), 0.02); m.fov = 58; }; return w;
}
W gtrlowShot() {
  auto w = ringDawn(); auto c = w->keep(gtr()); circle(*w, c, A0, [](double t) { return 300 + 1.35 * FAST * t; }); w->tick([=](double, World& q) { q.lamps = {{c->node->matrix().point({-3.0, 0.7, 0}), hex("#ffd9a0"), 0.5, 5}}; }); w->camera = [=](double t, Camera& m) { mat4 q = c->node->matrix(); double k = smoothstep(0, 2.9, t); m.pos = q.point({lerp(-5.4, 1.6, k), lerp(0.50, 0.62, k), lerp(1.9, 3.7, std::sin(PI * 0.5 * k))}) + rumble(t, 0.6) * 0.5; m.lookAt(q.point({lerp(0.2, 0.0, k), 1.10, 0}), lerp(0.08, -0.04, k)); m.fov = 66; }; return w;
}
// ================================================================== 12. the board again
W boardWorld(std::shared_ptr<Board>& b) { auto w = apron(); b = w->keep(board()); b->node->pos = {0, 0.30, -2.0}; w->add(b->node); return w; }
W climbShot() {
  std::shared_ptr<Board> b; auto w = boardWorld(b); const double HIT = 0.36; w->tick([=](double t, World&) { double u = clamp((t + 0.25) / (HIT + 0.25)), k = 1 - (1 - u) * (1 - u); double on = t < HIT ? 0 : t < HIT + 0.06 ? 1.6 : 1; b->show(1, 1, on, 0, lerp(219.5, 234.4, k)); });
  w->camera = [](double t, Camera& m) { double k = smoothstep(0, 2.5, t), h = t > 0.36 ? std::exp(-9 * (t - 0.36)) * std::sin(44 * (t - 0.36)) : 0; m.pos = {0.45 - 0.25 * k, 1.60 + 0.012 * h, 3.9 - 0.5 * k}; m.lookAt({0.05, 2.62, -2}, 0.01); m.fov = 56; }; return w;
}
W gapShot() {
  std::shared_ptr<Board> b; auto w = boardWorld(b); b->show(1, 1, 1, 0, 234.4); w->camera = [](double t, Camera& m) { double k = smoothstep(-0.1, 1.6, t); m.pos = {-0.55 + 0.20 * k, 2.02, 1.25 - 0.45 * k}; m.lookAt({0.10, 2.10, -2}, 0.02); m.fov = 50; }; return w;
}
// ================================================================== 13. 2020: a number with nothing in it
W olderShot() {
  std::shared_ptr<Board> b; auto w = apron(); auto a = person(*w, "nagata_2020", {0, 0, 0.2}, 0); a->key({.t = 0, .dur = 0, .face = "deadpan", .pose = "relaxed", .gaze = vec2{0, 0}}).key({.t = 0.75, .dur = 0.20, .face = "notice", .mouth = "line", .gaze = vec2{0.35, -0.95}, .pitch = -0.30}); a->blink({0.7}); a->live(*w); (void)b;
  w->camera = [](double t, Camera& m) { m.pos = {-0.25 + 0.10 * t, 1.42, 2.50 - 0.17 * t}; m.lookAt({0, 1.50, -0.4}, 0.02); m.fov = 56; }; return w;
}
W slotShot() {
  std::shared_ptr<Board> b; auto w = boardWorld(b); w->tick([=](double t, World&) { b->show(0.55, 0.55, 0.55, 0.34 * smoothstep(0.02, 0.35, t), 234.4); }); w->camera = [](double t, Camera& m) { double k = smoothstep(0, 2.1, t); m.pos = {-0.35 + 0.25 * k, 1.75 + 0.45 * k, 3.6 - 0.45 * k}; m.lookAt({0.05, 2.35 + 0.25 * k, -2}, 0.01); m.fov = 56; }; return w;
}
W folderShot() {
  auto w = inside(false); w->look.sun.k = 0.9; N s = group(); s->add(box({6, 0.1, 5}, {0, -0.05, 0}, surf("#6e4a34", {.pattern = Pat::Planks, .w = 2.0, .h = 0.26}))); w->add(bake(s)); Mat card = L("#d9b878"), in = L("#efe0b8"); N f = group(); f->add(box({0.50, 0.006, 0.36}, {0, 0.003, 0}, card, {.r = 0.002})); f->add(box({0.485, 0.002, 0.345}, {0, 0.0066, 0}, in)); N lid = group(); lid->add(box({0.50, 0.006, 0.36}, {0, 0.0, 0.18}, card, {.r = 0.002})); lid->add(box({0.17, 0.006, 0.06}, {0.13, 0, 0.375}, card, {.r = 0.002})); lid->add(decal(letters(1024, 500, "", "#3a2418", {{"249", 420}}, false), 0.40, 0.195, {0, 0.0040, 0.18}, {.rot = {-PI / 2, 0, 0}, .local = true})); lid->pos = {0, 0.012, -0.18}; lid->dynamic = true; f->add(lid); w->add(f); const double OPEN = 0.70;
  w->tick([=](double t, World& q) { double u = clamp((t - OPEN) / 0.36), e = u * u * (3 - 2 * u), h = u >= 1 ? std::exp(-8 * (t - OPEN - 0.36)) * std::sin(30 * (t - OPEN - 0.36)) : 0; lid->rot = euler(-(PI * 0.985 * e) + 0.03 * h, 0, 0); q.lamps = {{{0.40, 0.75, 0.35}, hex("#ffd9a0"), 0.13, 2.4}, {{-0.6, 0.7, -0.2}, hex("#7f9dff"), 0.14, 2.4}}; q.nearShadow = {{0, 0, 0}, 1.8}; });
  w->camera = [](double t, Camera& m) { double k = smoothstep(0.5, 1.6, t); m.pos = {0.05 - 0.02 * t, 0.94 - 0.03 * t, 0.42 - 0.14 * k}; m.lookAt({0, 0, -0.02 - 0.10 * k}, 0.04 - 0.02 * t); m.fov = 50; m.near = 0.02; }; return w;
}
W reachShot() {
  std::shared_ptr<Board> b; auto w = boardWorld(b); auto a = person(*w, "nagata_2020", {-0.62, 0, 0.55}, 0.9, 1, 0.2); a->key({.t = 0, .dur = 0, .face = "deadpan", .pose = "relaxed", .gaze = vec2{0.8, -0.95}, .yaw = 1.05, .pitch = -0.28}); a->blink({1.4}); a->live(*w); w->tick([=](double t, World&) { b->show(0.45, 0.45, 0.45, 0.34 + 0.10 * std::sin(3 * t), 234.4); });
  w->camera = [](double t, Camera& m) { double k = smoothstep(0, 3.1, t); m.pos = {-0.05 + 0.04 * k, 1.55 + 0.25 * k, 3.7 - 0.8 * k}; m.lookAt({-0.10 + 0.06 * k, 2.42 + 0.02 * k, -1.6}, 0.01); m.fov = 58; }; return w;
}
// the opening picture again, with nobody on the road yet: the film can start over from here
W lastShot() { auto w = ringDawn(); auto c = w->keep(v12()); circle(*w, c, A0, [](double t) { return -45 + 0.55 * FAST * t; }); c->node->visible = false; w->camera = [=](double t, Camera& m) { dashCam(m, c->node->matrix(), 0.9 * (1 - smoothstep(0.1, 1.35, t))); }; return w; }
}
RK_SCENE(nagata3) { return joinShots({
  {"dash", 1.6, dashShot}, {"wheel", 2.1667, wheelShot}, {"sorry", 2.1, sorryShot}, {"again", 1.5667, againShot}, {"who", 1.4, whoShot}, {"arrest", 2.2, arrestShot}, {"track", 1.8667, trackShot}, {"lift", 1.9, liftShot}, {"drop", 0.8333, dropShot}, {"turbos", 1.0667, turbosShot}, {"radrear", 1.8667, radrearShot}, {"radfront", 1.7333, radfrontShot}, {"streak", 1.7, streakShot}, {"shimmer", 1.7667, shimmerShot}, {"needle", 1.9, needleShot}, {"eyes", 1.9, eyesShot}, {"pass", 0.9, passShot}, {"bars", 2.4, barsShot}, {"ask", 1.3667, askShot}, {"board", 2.6, boardShot}, {"bay", 1.7333, bayShot}, {"shut", 1.5667, shutShot}, {"gtr", 2.0667, gtrShot}, {"gtrlow", 2.9667, gtrlowShot}, {"climb", 2.5, climbShot}, {"gap", 1.6, gapShot}, {"older", 2.0, olderShot}, {"slot", 1.9333, slotShot}, {"folder", 2.6, folderShot}, {"reach", 3.2667, reachShot}, {"last", 1.3333, lastShot}}); }
